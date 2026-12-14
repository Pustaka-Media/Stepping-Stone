<h1>Model Evaluation: Cross-Validation dan Metrics</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> Evaluasi model (cross-validation: k-fold, stratified; metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; overfitting/underfitting); aplikasi (ML produksi). TIDAK membahas feature engineering (dibahas di Buku 08)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini; Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini; Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — XGBoost dan LightGBM unggul di kompetisi data. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: Ridge dan Lasso menahan multikolinearitas dan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics. Ruang subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem nilai K optimal dipilih lewat validasi silang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (nilai K optimal dipilih lewat validasi silang); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics untuk dipakai pada bab berikutnya, "Bukti dan data mengenai overfitting/underfitting)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Bukti dan data mengenai overfitting/underfitting)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar overfitting/underfitting); Penerapan overfitting/underfitting) pada kasus nyata; Batas keabsahan dan kegagalan model overfitting/underfitting); Teknik pengukuran yang terkait dengan overfitting/underfitting). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai overfitting/underfitting) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian bukti dan data mengenai overfitting/underfitting). Pada akhir subbab, pembaca sanggup membedakan overfitting/underfitting) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai overfitting/underfitting).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai overfitting/underfitting)</li>
    <li>Pokok hubungan dasar overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting/underfitting) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Unsur istilah yang menyusunnya (overfitting/underfitting)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai overfitting/underfitting) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting/underfitting) diringkas oleh pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting/underfitting) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting/underfitting) dari awal sampai akhir: rumusan soal, penerapan pakem data tak seimbang menilai dengan precision, recall, F1 pada overfitting/underfitting), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting/underfitting) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting/underfitting) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai overfitting/underfitting). Ruang subbab berikutnya ("Penerapan overfitting/underfitting) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, overfitting/underfitting) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai overfitting/underfitting). Ke depan, hasilnya diteruskan ke "Penerapan overfitting/underfitting) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem residual adalah selisih prediksi dan nilai sebenarnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting/underfitting) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada overfitting/underfitting) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai overfitting/underfitting). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan overfitting/underfitting) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian bukti dan data mengenai overfitting/underfitting). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok overfitting/underfitting) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan overfitting/underfitting) pada kasus nyata dalam bukti dan data mengenai overfitting/underfitting)</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting/underfitting) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — overfitting/underfitting) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai overfitting/underfitting), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting/underfitting) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting/underfitting) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting/underfitting) dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada overfitting/underfitting), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting/underfitting) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting/underfitting) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai overfitting/underfitting). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar overfitting/underfitting)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting/underfitting) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada overfitting/underfitting) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai overfitting/underfitting). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem XGBoost dan LightGBM unggul di kompetisi data, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian bukti dan data mengenai overfitting/underfitting). Pada akhir subbab, pembaca sanggup membedakan overfitting/underfitting) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai overfitting/underfitting).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai overfitting/underfitting)</li>
    <li>Pokok kegagalan model overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting/underfitting), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — overfitting/underfitting) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai overfitting/underfitting). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting/underfitting).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting/underfitting), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai overfitting/underfitting) yang memuat overfitting/underfitting): diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada overfitting/underfitting) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting/underfitting) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting/underfitting), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai overfitting/underfitting) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan overfitting/underfitting) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan overfitting/underfitting) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian bukti dan data mengenai overfitting/underfitting). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai overfitting/underfitting) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan overfitting/underfitting) dalam bukti dan data mengenai overfitting/underfitting)</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting/underfitting) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — overfitting/underfitting) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai overfitting/underfitting). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting/underfitting) bertumpu pada pakem kelompok ini: Ridge dan Lasso menahan multikolinearitas dan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting/underfitting) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai overfitting/underfitting) diambil kasus yang memuat overfitting/underfitting), lalu overfitting/underfitting) dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting/underfitting) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting/underfitting) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai overfitting/underfitting). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model overfitting/underfitting)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai overfitting/underfitting) dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting/underfitting), kekeliruan khas pembaca adalah tertukar antara overfitting/underfitting) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian bukti dan data mengenai overfitting/underfitting). Pada akhir subbab, pembaca sanggup membedakan overfitting/underfitting) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai overfitting/underfitting).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam overfitting/underfitting) dalam bukti dan data mengenai overfitting/underfitting)</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting/underfitting) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting/underfitting) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai overfitting/underfitting), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting/underfitting) diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting/underfitting) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting/underfitting) dari awal sampai akhir: rumusan soal, penerapan pakem XGBoost dan LightGBM unggul di kompetisi data pada overfitting/underfitting), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting/underfitting) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting/underfitting) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai overfitting/underfitting) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan overfitting/underfitting)") dan subbab berikutnya ("Sintesis sementara mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting/underfitting) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian bukti dan data mengenai overfitting/underfitting). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting/underfitting) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai overfitting/underfitting) dalam bukti dan data mengenai overfitting/underfitting)</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting/underfitting) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (overfitting/underfitting)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai overfitting/underfitting) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting/underfitting) bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting/underfitting) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai overfitting/underfitting) diambil kasus yang memuat overfitting/underfitting), lalu overfitting/underfitting) dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting/underfitting) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting/underfitting) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai overfitting/underfitting). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai overfitting/underfitting) untuk dipakai pada bab berikutnya, "Keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai overfitting/underfitting) dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: accuracy — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: accuracy pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: accuracy dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: accuracy yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss meletakkan bekal bagi seluruh rangkaian keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: accuracy dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diringkas oleh pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: accuracy dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: accuracy yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: accuracy — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metrics: accuracy dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (metrics: accuracy; precision; recall) diurai lebih dulu, sebab kekeliruan pada keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: accuracy dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metrics: accuracy dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (metrics: accuracy; precision; recall) diurai lebih dulu, sebab kekeliruan pada keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: Ridge dan Lasso menahan multikolinearitas dan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, kekeliruan khas pembaca adalah tertukar antara metrics: accuracy dan precision, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: accuracy — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metrics: accuracy dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: Ridge dan Lasso menahan multikolinearitas dan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan metrics: accuracy dari precision dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metrics: accuracy dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: accuracy dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: accuracy yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem residual adalah selisih prediksi dan nilai sebenarnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar evaluasi model (cross-validation: k-fold, stratified; Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified; Penerapan evaluasi model (cross-validation: k-fold, stratified pada kasus nyata; Perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold, stratified. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan evaluasi model (cross-validation: k-fold, stratified secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil evaluasi model (cross-validation: k-fold dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok hubungan dasar evaluasi model (cross-validation: k-fold pada subbab ini</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: evaluasi model (cross-validation: k-fold, stratified dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — evaluasi model (cross-validation: k-fold; stratified — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada evaluasi model (cross-validation: k-fold, stratified bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal evaluasi model (cross-validation: k-fold, stratified dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified diambil kasus yang memuat evaluasi model (cross-validation: k-fold, lalu evaluasi model (cross-validation: k-fold, stratified dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data evaluasi model (cross-validation: k-fold dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga evaluasi model (cross-validation: k-fold, stratified harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, evaluasi model (cross-validation: k-fold, stratified meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada evaluasi model (cross-validation: k-fold, stratified, kekeliruan khas pembaca adalah tertukar antara evaluasi model (cross-validation: k-fold dan stratified, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan evaluasi model (cross-validation: k-fold, stratified secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil evaluasi model (cross-validation: k-fold dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung evaluasi model (cross-validation: k-fold pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah evaluasi model (cross-validation: k-fold, stratified, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — evaluasi model (cross-validation: k-fold; stratified — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks evaluasi model (cross-validation: k-fold, stratified.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada evaluasi model (cross-validation: k-fold, stratified, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified yang memuat evaluasi model (cross-validation: k-fold: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada evaluasi model (cross-validation: k-fold, stratified baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada evaluasi model (cross-validation: k-fold diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada evaluasi model (cross-validation: k-fold, stratified, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar evaluasi model (cross-validation: k-fold, stratified") dan subbab berikutnya ("Penerapan evaluasi model (cross-validation: k-fold, stratified pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar evaluasi model (cross-validation: k-fold, stratified" sebagai bekal masuk; tanpa bekal itu, evaluasi model (cross-validation: k-fold, stratified kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan evaluasi model (cross-validation: k-fold, stratified pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Ridge dan Lasso menahan multikolinearitas dan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan evaluasi model (cross-validation: k-fold, stratified pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan evaluasi model (cross-validation: k-fold, stratified secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok evaluasi model (cross-validation: k-fold tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan evaluasi model (cross-validation: k-fold dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok stratified pada kasus nyata pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: evaluasi model (cross-validation: k-fold, stratified dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — evaluasi model (cross-validation: k-fold; stratified — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada evaluasi model (cross-validation: k-fold, stratified bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal evaluasi model (cross-validation: k-fold, stratified dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified diambil kasus yang memuat evaluasi model (cross-validation: k-fold, lalu evaluasi model (cross-validation: k-fold, stratified dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data evaluasi model (cross-validation: k-fold dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga evaluasi model (cross-validation: k-fold, stratified harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified" sebagai bekal masuk; tanpa bekal itu, evaluasi model (cross-validation: k-fold, stratified kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold, stratified", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada evaluasi model (cross-validation: k-fold, stratified, kekeliruan khas pembaca adalah tertukar antara evaluasi model (cross-validation: k-fold dan stratified, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan evaluasi model (cross-validation: k-fold, stratified secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok evaluasi model (cross-validation: k-fold tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti evaluasi model (cross-validation: k-fold, stratified sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Unsur istilah yang menyusunnya (evaluasi model (cross-validation: k-fold; stratified) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur evaluasi model (cross-validation: k-fold, stratified diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi evaluasi model (cross-validation: k-fold, stratified pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus evaluasi model (cross-validation: k-fold dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada evaluasi model (cross-validation: k-fold, stratified, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data evaluasi model (cross-validation: k-fold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang evaluasi model (cross-validation: k-fold, stratified dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan evaluasi model (cross-validation: k-fold, stratified pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan evaluasi model (cross-validation: k-fold, stratified pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, evaluasi model (cross-validation: k-fold, stratified kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai evaluasi model (cross-validation: k-fold, stratified", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem data tak seimbang menilai dengan precision, recall, F1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil evaluasi model (cross-validation: k-fold, stratified sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan evaluasi model (cross-validation: k-fold, stratified secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil evaluasi model (cross-validation: k-fold dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai evaluasi model (cross-validation: k-fold dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah evaluasi model (cross-validation: k-fold, stratified, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — evaluasi model (cross-validation: k-fold; stratified — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks evaluasi model (cross-validation: k-fold, stratified.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada evaluasi model (cross-validation: k-fold, stratified, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified yang memuat evaluasi model (cross-validation: k-fold: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada evaluasi model (cross-validation: k-fold, stratified baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada evaluasi model (cross-validation: k-fold diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada evaluasi model (cross-validation: k-fold, stratified, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold, stratified" sebagai bekal masuk; tanpa bekal itu, evaluasi model (cross-validation: k-fold, stratified kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: accuracy dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok hubungan dasar metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (metrics: accuracy; precision; recall) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (nilai K optimal dipilih lewat validasi silang); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: accuracy dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: accuracy pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: accuracy dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: accuracy yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: accuracy dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok kegagalan model metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: accuracy — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metrics: accuracy dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: accuracy dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: accuracy yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: accuracy tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metrics: accuracy dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Ridge dan Lasso menahan multikolinearitas dan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: accuracy dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metrics: accuracy dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (metrics: accuracy; precision; recall) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: Ridge dan Lasso menahan multikolinearitas dan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: accuracy — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metrics: accuracy dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (metrics: accuracy; precision; recall) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss untuk dipakai pada bab berikutnya, "Teknik analisis terkait overfitting/underfitting)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Teknik analisis terkait overfitting/underfitting)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui mekanisme overfitting/underfitting) langkah demi langkah; Salah tafsir yang lazim mengenai overfitting/underfitting); Pertanyaan terbuka terkait overfitting/underfitting); Sejarah singkat pemahaman tentang overfitting/underfitting). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait overfitting/underfitting) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme overfitting/underfitting) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian teknik analisis terkait overfitting/underfitting). Pada akhir subbab, pembaca sanggup membedakan overfitting/underfitting) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait overfitting/underfitting).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme overfitting/underfitting) langkah demi langkah dalam teknik analisis terkait overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting/underfitting), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — overfitting/underfitting) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait overfitting/underfitting). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting/underfitting).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting/underfitting), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait overfitting/underfitting) yang memuat overfitting/underfitting): diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada overfitting/underfitting) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting/underfitting) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting/underfitting), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait overfitting/underfitting). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, overfitting/underfitting) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait overfitting/underfitting). Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada overfitting/underfitting) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (XGBoost dan LightGBM unggul di kompetisi data); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian teknik analisis terkait overfitting/underfitting). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok overfitting/underfitting) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai overfitting/underfitting) dalam teknik analisis terkait overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting/underfitting), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — overfitting/underfitting) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait overfitting/underfitting). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting/underfitting).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting/underfitting), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait overfitting/underfitting) yang memuat overfitting/underfitting): diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada overfitting/underfitting) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting/underfitting) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting/underfitting), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait overfitting/underfitting). Ruang subbab sebelumnya ("Mekanisme overfitting/underfitting) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme overfitting/underfitting) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada overfitting/underfitting) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (residual adalah selisih prediksi dan nilai sebenarnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian teknik analisis terkait overfitting/underfitting). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting/underfitting) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait overfitting/underfitting) dalam teknik analisis terkait overfitting/underfitting)</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting/underfitting) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (overfitting/underfitting)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait overfitting/underfitting) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting/underfitting) bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting/underfitting) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait overfitting/underfitting) diambil kasus yang memuat overfitting/underfitting), lalu overfitting/underfitting) dikerjakan mengikuti pakem nilai K optimal dipilih lewat validasi silang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting/underfitting) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting/underfitting) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait overfitting/underfitting). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan teknik analisis terkait overfitting/underfitting) dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian teknik analisis terkait overfitting/underfitting). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai overfitting/underfitting) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang overfitting/underfitting) dalam teknik analisis terkait overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting/underfitting) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (overfitting/underfitting)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait overfitting/underfitting) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting/underfitting) bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting/underfitting) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait overfitting/underfitting) diambil kasus yang memuat overfitting/underfitting), lalu overfitting/underfitting) dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting/underfitting) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting/underfitting) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait overfitting/underfitting) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait overfitting/underfitting)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan teknik analisis terkait overfitting/underfitting) dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian teknik analisis terkait overfitting/underfitting). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok overfitting/underfitting) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam overfitting/underfitting) dalam teknik analisis terkait overfitting/underfitting)</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting/underfitting), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting/underfitting) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait overfitting/underfitting), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting/underfitting).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting/underfitting), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait overfitting/underfitting) yang memuat overfitting/underfitting): diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada overfitting/underfitting) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting/underfitting) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting/underfitting), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait overfitting/underfitting). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait overfitting/underfitting) untuk dipakai pada bab berikutnya, "Metrics: accuracy, precision, recall, F1, ROC-AUC, log loss". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata; Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pada akhir subbab, pembaca sanggup membedakan metrics: accuracy dari precision dan memilih pendekatan yang tepat untuk masing-masing di dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian metrics: accuracy dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diringkas oleh pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: accuracy dari awal sampai akhir: rumusan soal, penerapan pakem XGBoost dan LightGBM unggul di kompetisi data pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: accuracy yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss meletakkan bekal bagi seluruh rangkaian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: accuracy tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok hubungan dasar metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diringkas oleh pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: accuracy dari awal sampai akhir: rumusan soal, penerapan pakem SVM efektif pada ruang berdimensi tinggi pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: accuracy yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Pengertian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem residual adalah selisih prediksi dan nilai sebenarnya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pada akhir subbab, pembaca sanggup membedakan metrics: accuracy dari precision dan memilih pendekatan yang tepat untuk masing-masing di dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan metrics: accuracy dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (metrics: accuracy; precision; recall) diurai lebih dulu, sebab kekeliruan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, kekeliruan khas pembaca adalah tertukar antara metrics: accuracy dan precision, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pada akhir subbab, pembaca sanggup membedakan metrics: accuracy dari precision dan memilih pendekatan yang tepat untuk masing-masing di dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok kegagalan model metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: accuracy — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metrics: accuracy dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem Ridge dan Lasso menahan multikolinearitas dan overfitting diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: accuracy tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metrics: accuracy dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (metrics: accuracy; precision; recall) diurai lebih dulu, sebab kekeliruan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Ridge dan Lasso menahan multikolinearitas dan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pada akhir subbab, pembaca sanggup membedakan metrics: accuracy dari precision dan memilih pendekatan yang tepat untuk masing-masing di dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metrics: accuracy dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: Ridge dan Lasso menahan multikolinearitas dan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang overfitting/underfitting)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Sejarah perkembangan pemahaman tentang overfitting/underfitting)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui mekanisme overfitting/underfitting) langkah demi langkah; Penerapan overfitting/underfitting) pada kasus nyata; Batas keabsahan dan kegagalan model overfitting/underfitting); Salah tafsir yang lazim mengenai overfitting/underfitting). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang overfitting/underfitting) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme overfitting/underfitting) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang overfitting/underfitting). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting/underfitting) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme overfitting/underfitting) langkah demi langkah dalam sejarah perkembangan pemahaman tentang overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting/underfitting) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (overfitting/underfitting)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang overfitting/underfitting) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting/underfitting) bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting/underfitting) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang overfitting/underfitting) diambil kasus yang memuat overfitting/underfitting), lalu overfitting/underfitting) dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting/underfitting) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting/underfitting) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang overfitting/underfitting). Ruang subbab berikutnya ("Penerapan overfitting/underfitting) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, overfitting/underfitting) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang overfitting/underfitting). Ke depan, hasilnya diteruskan ke "Penerapan overfitting/underfitting) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang overfitting/underfitting) dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting/underfitting), kekeliruan khas pembaca adalah tertukar antara overfitting/underfitting) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan overfitting/underfitting) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang overfitting/underfitting). Pada akhir subbab, pembaca sanggup membedakan overfitting/underfitting) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang overfitting/underfitting).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan overfitting/underfitting) pada kasus nyata dalam sejarah perkembangan pemahaman tentang overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting/underfitting) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting/underfitting) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang overfitting/underfitting), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting/underfitting) bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting/underfitting) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang overfitting/underfitting) diambil kasus yang memuat overfitting/underfitting), lalu overfitting/underfitting) dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting/underfitting) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting/underfitting) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang overfitting/underfitting). Ruang subbab sebelumnya ("Mekanisme overfitting/underfitting) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme overfitting/underfitting) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang overfitting/underfitting) dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting/underfitting), kekeliruan khas pembaca adalah tertukar antara overfitting/underfitting) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang overfitting/underfitting). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai overfitting/underfitting) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang overfitting/underfitting)</li>
    <li>Pokok kegagalan model overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting/underfitting) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting/underfitting) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang overfitting/underfitting), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting/underfitting) diringkas oleh pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting/underfitting) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting/underfitting) dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada overfitting/underfitting), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting/underfitting) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting/underfitting) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang overfitting/underfitting) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan overfitting/underfitting) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan overfitting/underfitting) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting/underfitting) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang overfitting/underfitting). Pada akhir subbab, pembaca sanggup membedakan overfitting/underfitting) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang overfitting/underfitting).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai overfitting/underfitting) dalam sejarah perkembangan pemahaman tentang overfitting/underfitting)</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting/underfitting) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting/underfitting) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang overfitting/underfitting), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting/underfitting) bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting/underfitting) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang overfitting/underfitting) diambil kasus yang memuat overfitting/underfitting), lalu overfitting/underfitting) dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting/underfitting) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting/underfitting) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang overfitting/underfitting). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model overfitting/underfitting)") dan subbab berikutnya ("Pertanyaan terbuka terkait overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang overfitting/underfitting) dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting/underfitting), kekeliruan khas pembaca adalah tertukar antara overfitting/underfitting) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang overfitting/underfitting). Pada akhir subbab, pembaca sanggup membedakan overfitting/underfitting) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang overfitting/underfitting).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait overfitting/underfitting) dalam sejarah perkembangan pemahaman tentang overfitting/underfitting)</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting/underfitting), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — overfitting/underfitting) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang overfitting/underfitting). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting/underfitting).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting/underfitting), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang overfitting/underfitting) yang memuat overfitting/underfitting): diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada overfitting/underfitting) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting/underfitting) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting/underfitting), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang overfitting/underfitting). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang overfitting/underfitting). Pada akhir subbab, pembaca sanggup membedakan overfitting/underfitting) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang overfitting/underfitting).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang overfitting/underfitting) dalam sejarah perkembangan pemahaman tentang overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting/underfitting) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting/underfitting) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang overfitting/underfitting), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting/underfitting) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting/underfitting) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting/underfitting) dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada overfitting/underfitting), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting/underfitting) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting/underfitting) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang overfitting/underfitting). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait overfitting/underfitting)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem residual adalah selisih prediksi dan nilai sebenarnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting/underfitting) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang overfitting/underfitting). Pada akhir subbab, pembaca sanggup membedakan overfitting/underfitting) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang overfitting/underfitting).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam overfitting/underfitting) dalam sejarah perkembangan pemahaman tentang overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting/underfitting), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (overfitting/underfitting)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang overfitting/underfitting) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting/underfitting).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting/underfitting), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang overfitting/underfitting) yang memuat overfitting/underfitting): diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada overfitting/underfitting) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting/underfitting) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting/underfitting), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang overfitting/underfitting). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang overfitting/underfitting) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aplikasi (ML produksi)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Parameter penentu dan sensitivitasnya pada aplikasi (ML produksi)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi (ML produksi); Batas keabsahan dan kegagalan model aplikasi (ML produksi); Pertanyaan terbuka terkait aplikasi (ML produksi); Sejarah singkat pemahaman tentang aplikasi (ML produksi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi (ML produksi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (ML produksi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (ML produksi) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (ML produksi) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (ML produksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — XGBoost dan LightGBM unggul di kompetisi data. Unsur istilah yang menyusunnya (aplikasi (ML produksi)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi (ML produksi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (ML produksi) bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (ML produksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi (ML produksi) diambil kasus yang memuat aplikasi (ML produksi), lalu aplikasi (ML produksi) dikerjakan mengikuti pakem nilai K optimal dipilih lewat validasi silang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (ML produksi) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (ML produksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (ML produksi) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aplikasi (ML produksi). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi (ML produksi) dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (ML produksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (ML produksi) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi)</li>
    <li>Pokok kegagalan model aplikasi (ML produksi) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (ML produksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — aplikasi (ML produksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (ML produksi) bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (ML produksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi (ML produksi) diambil kasus yang memuat aplikasi (ML produksi), lalu aplikasi (ML produksi) dikerjakan mengikuti pakem data tak seimbang menilai dengan precision, recall, F1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (ML produksi) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (ML produksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (ML produksi)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (ML produksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi (ML produksi) dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (ML produksi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (ML produksi) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (ML produksi) dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi)</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (ML produksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Istilah penyusunnya — aplikasi (ML produksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (ML produksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (ML produksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi (ML produksi) yang memuat aplikasi (ML produksi): diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada aplikasi (ML produksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (ML produksi) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (ML produksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (ML produksi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (ML produksi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (ML produksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (ML produksi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (ML produksi) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (ML produksi) dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi)</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (ML produksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (ML produksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi (ML produksi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (ML produksi) diringkas oleh pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (ML produksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (ML produksi) dari awal sampai akhir: rumusan soal, penerapan pakem data tak seimbang menilai dengan precision, recall, F1 pada aplikasi (ML produksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (ML produksi) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (ML produksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (ML produksi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (ML produksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (ML produksi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (ML produksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (ML produksi) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (ML produksi) dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi)</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (ML produksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (aplikasi (ML produksi)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi (ML produksi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (ML produksi) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (ML produksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (ML produksi) dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada aplikasi (ML produksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (ML produksi) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (ML produksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (ML produksi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (ML produksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aplikasi (ML produksi) untuk dipakai pada bab berikutnya, "Overfitting/underfitting)". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem data tak seimbang menilai dengan precision, recall, F1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (ML produksi) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Overfitting/underfitting)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian overfitting/underfitting) dan kedudukannya dalam bab ini; Mekanisme overfitting/underfitting) langkah demi langkah; Bukti, data, dan contoh pendukung overfitting/underfitting); Batas keabsahan dan kegagalan model overfitting/underfitting). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan overfitting/underfitting) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian overfitting/underfitting) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian overfitting/underfitting). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai overfitting/underfitting) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian overfitting/underfitting) dalam overfitting/underfitting)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting/underfitting), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (overfitting/underfitting)) diurai lebih dulu, sebab kekeliruan pada overfitting/underfitting) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting/underfitting).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting/underfitting), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang overfitting/underfitting) yang memuat overfitting/underfitting): diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada overfitting/underfitting) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting/underfitting) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting/underfitting), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini overfitting/underfitting) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme overfitting/underfitting) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, overfitting/underfitting) meletakkan bekal bagi seluruh rangkaian overfitting/underfitting). Ke depan, hasilnya diteruskan ke "Mekanisme overfitting/underfitting) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme overfitting/underfitting) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian overfitting/underfitting). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai overfitting/underfitting) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme overfitting/underfitting) langkah demi langkah dalam overfitting/underfitting)</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting/underfitting) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (overfitting/underfitting)) diurai lebih dulu, sebab kekeliruan pada overfitting/underfitting) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting/underfitting) bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting/underfitting) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi overfitting/underfitting) diambil kasus yang memuat overfitting/underfitting), lalu overfitting/underfitting) dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting/underfitting) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting/underfitting) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini overfitting/underfitting) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian overfitting/underfitting) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian overfitting/underfitting) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan overfitting/underfitting) dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting/underfitting), kekeliruan khas pembaca adalah tertukar antara overfitting/underfitting) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian overfitting/underfitting). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai overfitting/underfitting) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam overfitting/underfitting)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting/underfitting), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting/underfitting) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di overfitting/underfitting), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting/underfitting).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting/underfitting), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang overfitting/underfitting) yang memuat overfitting/underfitting): diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada overfitting/underfitting) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting/underfitting) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting/underfitting), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam overfitting/underfitting). Ruang subbab sebelumnya ("Mekanisme overfitting/underfitting) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme overfitting/underfitting) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian overfitting/underfitting). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok overfitting/underfitting) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam overfitting/underfitting)</li>
    <li>Pokok kegagalan model overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting/underfitting) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting/underfitting) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di overfitting/underfitting), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting/underfitting) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting/underfitting) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting/underfitting) dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada overfitting/underfitting), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting/underfitting) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting/underfitting) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam overfitting/underfitting). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung overfitting/underfitting)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem residual adalah selisih prediksi dan nilai sebenarnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting/underfitting) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian overfitting/underfitting). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting/underfitting) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai overfitting/underfitting) dalam overfitting/underfitting)</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting/underfitting) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — overfitting/underfitting) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam overfitting/underfitting). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting/underfitting) bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting/underfitting) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi overfitting/underfitting) diambil kasus yang memuat overfitting/underfitting), lalu overfitting/underfitting) dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting/underfitting) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting/underfitting) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam overfitting/underfitting). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model overfitting/underfitting)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan overfitting/underfitting) dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting/underfitting), kekeliruan khas pembaca adalah tertukar antara overfitting/underfitting) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian overfitting/underfitting). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok overfitting/underfitting) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan overfitting/underfitting) dalam overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting/underfitting), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting/underfitting) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di overfitting/underfitting), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting/underfitting).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting/underfitting), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang overfitting/underfitting) yang memuat overfitting/underfitting): diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada overfitting/underfitting) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting/underfitting) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting/underfitting), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam overfitting/underfitting). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal overfitting/underfitting) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar aplikasi (ML produksi)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada overfitting/underfitting) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (residual adalah selisih prediksi dan nilai sebenarnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pertanyaan terbuka seputar aplikasi (ML produksi)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui mekanisme aplikasi (ML produksi) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (ML produksi); Penerapan aplikasi (ML produksi) pada kasus nyata; Teknik pengukuran yang terkait dengan aplikasi (ML produksi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi (ML produksi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (ML produksi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (ML produksi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (ML produksi) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (ML produksi) langkah demi langkah dalam pertanyaan terbuka seputar aplikasi (ML produksi)</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (ML produksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (ML produksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi (ML produksi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (ML produksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (ML produksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (ML produksi) yang memuat aplikasi (ML produksi): diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada aplikasi (ML produksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (ML produksi) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (ML produksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi (ML produksi). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (ML produksi) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar aplikasi (ML produksi). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (ML produksi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data tak seimbang menilai dengan precision, recall, F1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (ML produksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (ML produksi) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi (ML produksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar aplikasi (ML produksi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (ML produksi) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (ML produksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Unsur istilah yang menyusunnya (aplikasi (ML produksi)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi (ML produksi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (ML produksi) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (ML produksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (ML produksi) dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada aplikasi (ML produksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (ML produksi) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (ML produksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (ML produksi). Ruang subbab sebelumnya ("Mekanisme aplikasi (ML produksi) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi (ML produksi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (ML produksi) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (ML produksi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem data tak seimbang menilai dengan precision, recall, F1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (ML produksi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (ML produksi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (ML produksi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (ML produksi) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (ML produksi) pada kasus nyata dalam pertanyaan terbuka seputar aplikasi (ML produksi)</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (ML produksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (ML produksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi (ML produksi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (ML produksi) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (ML produksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (ML produksi) dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada aplikasi (ML produksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (ML produksi) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (ML produksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (ML produksi). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (ML produksi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (ML produksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem data tak seimbang menilai dengan precision, recall, F1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (ML produksi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (ML produksi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar aplikasi (ML produksi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem XGBoost dan LightGBM unggul di kompetisi data, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (ML produksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (ML produksi) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi (ML produksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (ML produksi) dalam pertanyaan terbuka seputar aplikasi (ML produksi)</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (ML produksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — SVM efektif pada ruang berdimensi tinggi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (ML produksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi (ML produksi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (ML produksi) bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (ML produksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi (ML produksi) diambil kasus yang memuat aplikasi (ML produksi), lalu aplikasi (ML produksi) dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (ML produksi) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (ML produksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (ML produksi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (ML produksi) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (ML produksi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi (ML produksi) dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (ML produksi), kekeliruan khas pembaca adalah tertukar antara aplikasi (ML produksi) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (ML produksi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (ML produksi) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi (ML produksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (ML produksi) dalam pertanyaan terbuka seputar aplikasi (ML produksi)</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (ML produksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — SVM efektif pada ruang berdimensi tinggi. Unsur istilah yang menyusunnya (aplikasi (ML produksi)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi (ML produksi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (ML produksi) bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (ML produksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi (ML produksi) diambil kasus yang memuat aplikasi (ML produksi), lalu aplikasi (ML produksi) dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (ML produksi) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (ML produksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (ML produksi). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (ML produksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar aplikasi (ML produksi) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi (ML produksi) dengan pakem data tak seimbang menilai dengan precision, recall, F1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah; Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pada akhir subbab, pembaca sanggup membedakan metrics: accuracy dari precision dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok hubungan dasar metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (metrics: accuracy; precision; recall) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: accuracy dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: accuracy yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ke depan, hasilnya diteruskan ke "Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SVM efektif pada ruang berdimensi tinggi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: accuracy tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metrics: accuracy dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, kekeliruan khas pembaca adalah tertukar antara metrics: accuracy dan precision, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: accuracy — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: accuracy pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (metrics: accuracy; precision; recall) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: accuracy dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: accuracy yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: accuracy — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai metrics: accuracy dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SVM efektif pada ruang berdimensi tinggi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: accuracy tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metrics: accuracy dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diringkas oleh pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: accuracy dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: accuracy yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: accuracy — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metrics: accuracy dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: accuracy tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metrics: accuracy dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diringkas oleh pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: accuracy dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: accuracy yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi (ML produksi)". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Bukti dan data mengenai aplikasi (ML produksi)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi (ML produksi); Salah tafsir yang lazim mengenai aplikasi (ML produksi); Teknik pengukuran yang terkait dengan aplikasi (ML produksi); Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi (ML produksi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (ML produksi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (ML produksi) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai aplikasi (ML produksi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (ML produksi) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (ML produksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (aplikasi (ML produksi)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi (ML produksi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (ML produksi) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (ML produksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (ML produksi) dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada aplikasi (ML produksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (ML produksi) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (ML produksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (ML produksi). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (ML produksi) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi (ML produksi). Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (ML produksi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (ML produksi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (ML produksi) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (ML produksi) dalam bukti dan data mengenai aplikasi (ML produksi)</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (ML produksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (ML produksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi (ML produksi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (ML produksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (ML produksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (ML produksi) yang memuat aplikasi (ML produksi): diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada aplikasi (ML produksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (ML produksi) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (ML produksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi (ML produksi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (ML produksi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (ML produksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (ML produksi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data tak seimbang menilai dengan precision, recall, F1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (ML produksi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (ML produksi) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (ML produksi) dalam bukti dan data mengenai aplikasi (ML produksi)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (ML produksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (ML produksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi (ML produksi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (ML produksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (ML produksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (ML produksi) yang memuat aplikasi (ML produksi): diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada aplikasi (ML produksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (ML produksi) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (ML produksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (ML produksi). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (ML produksi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (ML produksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Ridge dan Lasso menahan multikolinearitas dan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (ML produksi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data tak seimbang menilai dengan precision, recall, F1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (ML produksi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (ML produksi) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (ML produksi) dalam bukti dan data mengenai aplikasi (ML produksi)</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (ML produksi) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — XGBoost dan LightGBM unggul di kompetisi data. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (ML produksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi (ML produksi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (ML produksi) bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (ML produksi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi (ML produksi) diambil kasus yang memuat aplikasi (ML produksi), lalu aplikasi (ML produksi) dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (ML produksi) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (ML produksi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (ML produksi). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (ML produksi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (ML produksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi (ML produksi) dengan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (ML produksi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (ML produksi) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (ML produksi) dalam bukti dan data mengenai aplikasi (ML produksi)</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (ML produksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (aplikasi (ML produksi)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi (ML produksi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (ML produksi) diringkas oleh pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (ML produksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (ML produksi) dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada aplikasi (ML produksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (ML produksi) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (ML produksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (ML produksi). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi (ML produksi) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (ML produksi) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar evaluasi model (cross-validation: k-fold, stratified; Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified; Batas keabsahan dan kegagalan model evaluasi model (cross-validation: k-fold, stratified; Salah tafsir yang lazim mengenai evaluasi model (cross-validation: k-fold, stratified. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan evaluasi model (cross-validation: k-fold, stratified secara tepat dalam rangkaian contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai evaluasi model (cross-validation: k-fold — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok hubungan dasar evaluasi model (cross-validation: k-fold pada subbab ini</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: evaluasi model (cross-validation: k-fold, stratified dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — evaluasi model (cross-validation: k-fold; stratified — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada evaluasi model (cross-validation: k-fold, stratified bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal evaluasi model (cross-validation: k-fold, stratified dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified diambil kasus yang memuat evaluasi model (cross-validation: k-fold, lalu evaluasi model (cross-validation: k-fold, stratified dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data evaluasi model (cross-validation: k-fold dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga evaluasi model (cross-validation: k-fold, stratified harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, evaluasi model (cross-validation: k-fold, stratified meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada evaluasi model (cross-validation: k-fold, stratified, kekeliruan khas pembaca adalah tertukar antara evaluasi model (cross-validation: k-fold dan stratified, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan evaluasi model (cross-validation: k-fold, stratified secara tepat dalam rangkaian contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai evaluasi model (cross-validation: k-fold — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung evaluasi model (cross-validation: k-fold pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti evaluasi model (cross-validation: k-fold, stratified sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: SVM efektif pada ruang berdimensi tinggi. Pembaca dikenalkan pada kosakata pokoknya — evaluasi model (cross-validation: k-fold; stratified — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur evaluasi model (cross-validation: k-fold, stratified diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi evaluasi model (cross-validation: k-fold, stratified pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus evaluasi model (cross-validation: k-fold dari awal sampai akhir: rumusan soal, penerapan pakem XGBoost dan LightGBM unggul di kompetisi data pada evaluasi model (cross-validation: k-fold, stratified, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data evaluasi model (cross-validation: k-fold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang evaluasi model (cross-validation: k-fold, stratified dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar evaluasi model (cross-validation: k-fold, stratified") dan subbab berikutnya ("Batas keabsahan dan kegagalan model evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar evaluasi model (cross-validation: k-fold, stratified" sebagai bekal masuk; tanpa bekal itu, evaluasi model (cross-validation: k-fold, stratified kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model evaluasi model (cross-validation: k-fold, stratified", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem nilai K optimal dipilih lewat validasi silang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil evaluasi model (cross-validation: k-fold, stratified sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan evaluasi model (cross-validation: k-fold, stratified secara tepat dalam rangkaian contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok evaluasi model (cross-validation: k-fold tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok kegagalan model evaluasi model (cross-validation: k-fold pada subbab ini</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: evaluasi model (cross-validation: k-fold, stratified dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — residual adalah selisih prediksi dan nilai sebenarnya. Istilah penyusunnya — evaluasi model (cross-validation: k-fold; stratified — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada evaluasi model (cross-validation: k-fold, stratified bertumpu pada pakem kelompok ini: Ridge dan Lasso menahan multikolinearitas dan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal evaluasi model (cross-validation: k-fold, stratified dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified diambil kasus yang memuat evaluasi model (cross-validation: k-fold, lalu evaluasi model (cross-validation: k-fold, stratified dikerjakan mengikuti pakem data tak seimbang menilai dengan precision, recall, F1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data evaluasi model (cross-validation: k-fold dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga evaluasi model (cross-validation: k-fold, stratified harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified") dan subbab berikutnya ("Salah tafsir yang lazim mengenai evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified" sebagai bekal masuk; tanpa bekal itu, evaluasi model (cross-validation: k-fold, stratified kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai evaluasi model (cross-validation: k-fold, stratified", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan evaluasi model (cross-validation: k-fold, stratified secara tepat dalam rangkaian contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok evaluasi model (cross-validation: k-fold tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai evaluasi model (cross-validation: k-fold dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti evaluasi model (cross-validation: k-fold, stratified sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Pembaca dikenalkan pada kosakata pokoknya — evaluasi model (cross-validation: k-fold; stratified — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur evaluasi model (cross-validation: k-fold, stratified diringkas oleh pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi evaluasi model (cross-validation: k-fold, stratified pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus evaluasi model (cross-validation: k-fold dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada evaluasi model (cross-validation: k-fold, stratified, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data evaluasi model (cross-validation: k-fold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang evaluasi model (cross-validation: k-fold, stratified dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model evaluasi model (cross-validation: k-fold, stratified") dan subbab berikutnya ("Sejarah singkat pemahaman tentang evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model evaluasi model (cross-validation: k-fold, stratified" sebagai bekal masuk; tanpa bekal itu, evaluasi model (cross-validation: k-fold, stratified kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang evaluasi model (cross-validation: k-fold, stratified", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil evaluasi model (cross-validation: k-fold, stratified sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada evaluasi model (cross-validation: k-fold, stratified rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem residual adalah selisih prediksi dan nilai sebenarnya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan evaluasi model (cross-validation: k-fold, stratified secara tepat dalam rangkaian contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai evaluasi model (cross-validation: k-fold — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang evaluasi model (cross-validation: k-fold dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: evaluasi model (cross-validation: k-fold, stratified dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — evaluasi model (cross-validation: k-fold; stratified — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada evaluasi model (cross-validation: k-fold, stratified bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal evaluasi model (cross-validation: k-fold, stratified dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified diambil kasus yang memuat evaluasi model (cross-validation: k-fold, lalu evaluasi model (cross-validation: k-fold, stratified dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data evaluasi model (cross-validation: k-fold dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga evaluasi model (cross-validation: k-fold, stratified harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai evaluasi model (cross-validation: k-fold, stratified") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai evaluasi model (cross-validation: k-fold, stratified" sebagai bekal masuk; tanpa bekal itu, evaluasi model (cross-validation: k-fold, stratified kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold, stratified", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan evaluasi model (cross-validation: k-fold, stratified secara tepat dalam rangkaian contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai evaluasi model (cross-validation: k-fold — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah evaluasi model (cross-validation: k-fold, stratified, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — evaluasi model (cross-validation: k-fold; stratified — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks evaluasi model (cross-validation: k-fold, stratified.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada evaluasi model (cross-validation: k-fold, stratified, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified yang memuat evaluasi model (cross-validation: k-fold: diketahui dan ditanyakan ditulis lebih dulu, pakem Ridge dan Lasso menahan multikolinearitas dan overfitting diterapkan pada evaluasi model (cross-validation: k-fold, stratified baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada evaluasi model (cross-validation: k-fold diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada evaluasi model (cross-validation: k-fold, stratified, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang evaluasi model (cross-validation: k-fold, stratified" sebagai bekal masuk; tanpa bekal itu, evaluasi model (cross-validation: k-fold, stratified kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified untuk dipakai pada bab berikutnya, "Studi kasus: overfitting/underfitting) pada sistem nyata". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Studi kasus: overfitting/underfitting) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar overfitting/underfitting); Mekanisme overfitting/underfitting) langkah demi langkah; Bukti, data, dan contoh pendukung overfitting/underfitting); Penerapan overfitting/underfitting) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: overfitting/underfitting) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian studi kasus: overfitting/underfitting) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai overfitting/underfitting) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: overfitting/underfitting) pada sistem nyata</li>
    <li>Pokok hubungan dasar overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting/underfitting), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting/underfitting) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: overfitting/underfitting) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting/underfitting).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting/underfitting), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: overfitting/underfitting) pada sistem nyata yang memuat overfitting/underfitting): diketahui dan ditanyakan ditulis lebih dulu, pakem data tak seimbang menilai dengan precision, recall, F1 diterapkan pada overfitting/underfitting) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting/underfitting) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting/underfitting), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: overfitting/underfitting) pada sistem nyata. Ruang subbab berikutnya ("Mekanisme overfitting/underfitting) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, overfitting/underfitting) meletakkan bekal bagi seluruh rangkaian studi kasus: overfitting/underfitting) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme overfitting/underfitting) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada overfitting/underfitting) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (residual adalah selisih prediksi dan nilai sebenarnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme overfitting/underfitting) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian studi kasus: overfitting/underfitting) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai overfitting/underfitting) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme overfitting/underfitting) langkah demi langkah dalam studi kasus: overfitting/underfitting) pada sistem nyata</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting/underfitting) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting/underfitting) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: overfitting/underfitting) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting/underfitting) diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting/underfitting) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting/underfitting) dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada overfitting/underfitting), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting/underfitting) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting/underfitting) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: overfitting/underfitting) pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar overfitting/underfitting)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting/underfitting) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada overfitting/underfitting) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: overfitting/underfitting) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SVM efektif pada ruang berdimensi tinggi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian studi kasus: overfitting/underfitting) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting/underfitting) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: overfitting/underfitting) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting/underfitting), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (overfitting/underfitting)) diurai lebih dulu, sebab kekeliruan pada studi kasus: overfitting/underfitting) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting/underfitting).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting/underfitting), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: overfitting/underfitting) pada sistem nyata yang memuat overfitting/underfitting): diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada overfitting/underfitting) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting/underfitting) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting/underfitting), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: overfitting/underfitting) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme overfitting/underfitting) langkah demi langkah") dan subbab berikutnya ("Penerapan overfitting/underfitting) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme overfitting/underfitting) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan overfitting/underfitting) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan overfitting/underfitting) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian studi kasus: overfitting/underfitting) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan overfitting/underfitting) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: overfitting/underfitting) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan overfitting/underfitting) pada kasus nyata dalam studi kasus: overfitting/underfitting) pada sistem nyata</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting/underfitting) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (overfitting/underfitting)) diurai lebih dulu, sebab kekeliruan pada studi kasus: overfitting/underfitting) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting/underfitting) bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting/underfitting) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: overfitting/underfitting) pada sistem nyata diambil kasus yang memuat overfitting/underfitting), lalu overfitting/underfitting) dikerjakan mengikuti pakem data tak seimbang menilai dengan precision, recall, F1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting/underfitting) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting/underfitting) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: overfitting/underfitting) pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung overfitting/underfitting)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: overfitting/underfitting) pada sistem nyata dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting/underfitting), kekeliruan khas pembaca adalah tertukar antara overfitting/underfitting) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian studi kasus: overfitting/underfitting) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting/underfitting) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai overfitting/underfitting) dalam studi kasus: overfitting/underfitting) pada sistem nyata</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting/underfitting) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — overfitting/underfitting) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: overfitting/underfitting) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting/underfitting) bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting/underfitting) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: overfitting/underfitting) pada sistem nyata diambil kasus yang memuat overfitting/underfitting), lalu overfitting/underfitting) dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting/underfitting) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting/underfitting) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: overfitting/underfitting) pada sistem nyata. Ruang subbab sebelumnya ("Penerapan overfitting/underfitting) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan overfitting/underfitting) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: overfitting/underfitting) pada sistem nyata untuk dipakai pada bab berikutnya, "Studi kasus: aplikasi (ML produksi) pada sistem nyata". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: overfitting/underfitting) pada sistem nyata dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting/underfitting), kekeliruan khas pembaca adalah tertukar antara overfitting/underfitting) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi kasus: aplikasi (ML produksi) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian aplikasi (ML produksi) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi (ML produksi); Penerapan aplikasi (ML produksi) pada kasus nyata; Pertanyaan terbuka terkait aplikasi (ML produksi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi (ML produksi) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (ML produksi) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian studi kasus: aplikasi (ML produksi) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (ML produksi) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (ML produksi) dalam studi kasus: aplikasi (ML produksi) pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (ML produksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — aplikasi (ML produksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi (ML produksi) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (ML produksi) diringkas oleh pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (ML produksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (ML produksi) dari awal sampai akhir: rumusan soal, penerapan pakem XGBoost dan LightGBM unggul di kompetisi data pada aplikasi (ML produksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (ML produksi) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (ML produksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (ML produksi) pada sistem nyata. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (ML produksi) meletakkan bekal bagi seluruh rangkaian studi kasus: aplikasi (ML produksi) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem residual adalah selisih prediksi dan nilai sebenarnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (ML produksi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian studi kasus: aplikasi (ML produksi) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (ML produksi) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: aplikasi (ML produksi) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (ML produksi) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (ML produksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (ML produksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi (ML produksi) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (ML produksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (ML produksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (ML produksi) pada sistem nyata yang memuat aplikasi (ML produksi): diketahui dan ditanyakan ditulis lebih dulu, pakem Ridge dan Lasso menahan multikolinearitas dan overfitting diterapkan pada aplikasi (ML produksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (ML produksi) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (ML produksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi (ML produksi) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (ML produksi) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (ML produksi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (ML produksi) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (ML produksi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (ML produksi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian studi kasus: aplikasi (ML produksi) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (ML produksi) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (ML produksi) pada kasus nyata dalam studi kasus: aplikasi (ML produksi) pada sistem nyata</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (ML produksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (aplikasi (ML produksi)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (ML produksi) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (ML produksi) diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (ML produksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (ML produksi) dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada aplikasi (ML produksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (ML produksi) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (ML produksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (ML produksi) pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (ML produksi)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (ML produksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (ML produksi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (ML produksi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: aplikasi (ML produksi) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data tak seimbang menilai dengan precision, recall, F1, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian studi kasus: aplikasi (ML produksi) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi (ML produksi) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi (ML produksi) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (ML produksi) dalam studi kasus: aplikasi (ML produksi) pada sistem nyata</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (ML produksi) sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Unsur istilah yang menyusunnya (aplikasi (ML produksi)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (ML produksi) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (ML produksi) diringkas oleh pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (ML produksi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (ML produksi) dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada aplikasi (ML produksi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (ML produksi) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (ML produksi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi (ML produksi) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (ML produksi) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (ML produksi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (ML produksi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian studi kasus: aplikasi (ML produksi) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (ML produksi) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (ML produksi) dalam studi kasus: aplikasi (ML produksi) pada sistem nyata</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (ML produksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Istilah penyusunnya — aplikasi (ML produksi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi (ML produksi) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (ML produksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (ML produksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (ML produksi) pada sistem nyata yang memuat aplikasi (ML produksi): diketahui dan ditanyakan ditulis lebih dulu, pakem Ridge dan Lasso menahan multikolinearitas dan overfitting diterapkan pada aplikasi (ML produksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (ML produksi) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (ML produksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi (ML produksi) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (ML produksi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (ML produksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian studi kasus: aplikasi (ML produksi) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (ML produksi) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (ML produksi) dalam studi kasus: aplikasi (ML produksi) pada sistem nyata</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (ML produksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: XGBoost dan LightGBM unggul di kompetisi data. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (ML produksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi (ML produksi) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (ML produksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (ML produksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (ML produksi) pada sistem nyata yang memuat aplikasi (ML produksi): diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada aplikasi (ML produksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (ML produksi) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (ML produksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (ML produksi) pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (ML produksi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (ML produksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (ML produksi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Ridge dan Lasso menahan multikolinearitas dan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (ML produksi) secara tepat dalam rangkaian studi kasus: aplikasi (ML produksi) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (ML produksi) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (ML produksi) dalam studi kasus: aplikasi (ML produksi) pada sistem nyata</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (ML produksi), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: nilai K optimal dipilih lewat validasi silang. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (ML produksi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi (ML produksi) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (ML produksi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (ML produksi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (ML produksi) pada sistem nyata yang memuat aplikasi (ML produksi): diketahui dan ditanyakan ditulis lebih dulu, pakem Ridge dan Lasso menahan multikolinearitas dan overfitting diterapkan pada aplikasi (ML produksi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (ML produksi) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (ML produksi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi (ML produksi) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (ML produksi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (ML produksi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aplikasi (ML produksi) pada sistem nyata untuk dipakai pada bab berikutnya, "Mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dan kedudukannya dalam bab ini; Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah; Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: accuracy tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian metrics: accuracy dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab berikutnya ("Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss meletakkan bekal bagi seluruh rangkaian mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ke depan, hasilnya diteruskan ke "Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: accuracy dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metrics: accuracy dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Pengertian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, kekeliruan khas pembaca adalah tertukar antara metrics: accuracy dan precision, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: accuracy tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: accuracy pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah") dan subbab berikutnya ("Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: accuracy — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan metrics: accuracy dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (metrics: accuracy; precision; recall) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: accuracy dari awal sampai akhir: rumusan soal, penerapan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: accuracy yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem residual adalah selisih prediksi dan nilai sebenarnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SVM efektif pada ruang berdimensi tinggi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pada akhir subbab, pembaca sanggup membedakan metrics: accuracy dari precision dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metrics: accuracy dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem Ridge dan Lasso menahan multikolinearitas dan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pada akhir subbab, pembaca sanggup membedakan metrics: accuracy dari precision dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metrics: accuracy dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: residual adalah selisih prediksi dan nilai sebenarnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, kekeliruan khas pembaca adalah tertukar antara metrics: accuracy dan precision, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pada akhir subbab, pembaca sanggup membedakan metrics: accuracy dari precision dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metrics: accuracy dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: SVM efektif pada ruang berdimensi tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem nilai K optimal dipilih lewat validasi silang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah; Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: accuracy — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok hubungan dasar metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (metrics: accuracy; precision; recall) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: Ridge dan Lasso menahan multikolinearitas dan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ke depan, hasilnya diteruskan ke "Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan pakem nilai K optimal dipilih lewat validasi silang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, kekeliruan khas pembaca adalah tertukar antara metrics: accuracy dan precision, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: accuracy dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metrics: accuracy dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (residual adalah selisih prediksi dan nilai sebenarnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pada akhir subbab, pembaca sanggup membedakan metrics: accuracy dari precision dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: accuracy pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (metrics: accuracy; precision; recall) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem XGBoost dan LightGBM unggul di kompetisi data diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: accuracy dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai metrics: accuracy dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SVM efektif pada ruang berdimensi tinggi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: accuracy dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metrics: accuracy dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metrics: accuracy, precision, recall, F1, ROC-AUC, log loss diringkas oleh pakem kelompok berikut: Ridge dan Lasso menahan multikolinearitas dan overfitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metrics: accuracy dari awal sampai akhir: rumusan soal, penerapan pakem residual adalah selisih prediksi dan nilai sebenarnya pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metrics: accuracy yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem SVM efektif pada ruang berdimensi tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metrics: accuracy dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metrics: accuracy dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss untuk dipakai pada bab berikutnya, "Keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (residual adalah selisih prediksi dan nilai sebenarnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian overfitting/underfitting) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar overfitting/underfitting); Penerapan overfitting/underfitting) pada kasus nyata; Salah tafsir yang lazim mengenai overfitting/underfitting). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian overfitting/underfitting) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan overfitting/underfitting) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian overfitting/underfitting) dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting/underfitting), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting/underfitting) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting/underfitting).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting/underfitting), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini yang memuat overfitting/underfitting): diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada overfitting/underfitting) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting/underfitting) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting/underfitting), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, overfitting/underfitting) meletakkan bekal bagi seluruh rangkaian keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem residual adalah selisih prediksi dan nilai sebenarnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting/underfitting) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting/underfitting) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — overfitting/underfitting) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting/underfitting) bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting/underfitting) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini diambil kasus yang memuat overfitting/underfitting), lalu overfitting/underfitting) dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting/underfitting) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting/underfitting) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian overfitting/underfitting) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan overfitting/underfitting) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian overfitting/underfitting) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan overfitting/underfitting) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting/underfitting), kekeliruan khas pembaca adalah tertukar antara overfitting/underfitting) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan overfitting/underfitting) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai overfitting/underfitting) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan overfitting/underfitting) pada kasus nyata dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting/underfitting) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Unsur istilah yang menyusunnya (overfitting/underfitting)) diurai lebih dulu, sebab kekeliruan pada keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting/underfitting) bertumpu pada pakem kelompok ini: data tak seimbang menilai dengan precision, recall, F1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting/underfitting) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini diambil kasus yang memuat overfitting/underfitting), lalu overfitting/underfitting) dikerjakan mengikuti pakem nilai K optimal dipilih lewat validasi silang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting/underfitting) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting/underfitting) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar overfitting/underfitting)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting/underfitting), kekeliruan khas pembaca adalah tertukar antara overfitting/underfitting) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting/underfitting) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai overfitting/underfitting) dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting/underfitting) dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — Ridge dan Lasso menahan multikolinearitas dan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting/underfitting) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting/underfitting) bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting/underfitting) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini diambil kasus yang memuat overfitting/underfitting), lalu overfitting/underfitting) dikerjakan mengikuti pakem data tak seimbang menilai dengan precision, recall, F1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting/underfitting) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting/underfitting) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan overfitting/underfitting) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan overfitting/underfitting) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang overfitting/underfitting)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini dengan pakem SVM efektif pada ruang berdimensi tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting/underfitting), kekeliruan khas pembaca adalah tertukar antara overfitting/underfitting) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting/underfitting) secara tepat dalam rangkaian keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan overfitting/underfitting) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang overfitting/underfitting) dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting/underfitting), dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: Ridge dan Lasso menahan multikolinearitas dan overfitting. Istilah penyusunnya — overfitting/underfitting) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: residual adalah selisih prediksi dan nilai sebenarnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting/underfitting).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting/underfitting), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini yang memuat overfitting/underfitting): diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada overfitting/underfitting) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting/underfitting) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting/underfitting), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai overfitting/underfitting)" sebagai bekal masuk; tanpa bekal itu, overfitting/underfitting) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan metrics: accuracy dari precision dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata</li>
    <li>Pokok hubungan dasar metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss meletakkan bekal bagi seluruh rangkaian studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (nilai K optimal dipilih lewat validasi silang); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan metrics: accuracy dari precision dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: accuracy pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem XGBoost dan LightGBM unggul di kompetisi data sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata dengan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: accuracy — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata</li>
    <li>Pokok kegagalan model metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem XGBoost dan LightGBM unggul di kompetisi data dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: accuracy tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metrics: accuracy dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — metrics: accuracy; precision; recall — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata dengan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metrics: accuracy — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metrics: accuracy dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Pembaca dikenalkan pada kosakata pokoknya — metrics: accuracy; precision; recall — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss bertumpu pada pakem kelompok ini: Ridge dan Lasso menahan multikolinearitas dan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata diambil kasus yang memuat metrics: accuracy, lalu metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dikerjakan mengikuti pakem residual adalah selisih prediksi dan nilai sebenarnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metrics: accuracy dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metrics: accuracy, precision, recall, F1, ROC-AUC, log loss harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata dengan pakem XGBoost dan LightGBM unggul di kompetisi data; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, kekeliruan khas pembaca adalah tertukar antara metrics: accuracy dan precision, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss secara tepat dalam rangkaian studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metrics: accuracy tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metrics: accuracy dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (metrics: accuracy; precision; recall) diurai lebih dulu, sebab kekeliruan pada studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: XGBoost dan LightGBM unggul di kompetisi data. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metrics: accuracy, precision, recall, F1, ROC-AUC, log loss.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata yang memuat metrics: accuracy: diketahui dan ditanyakan ditulis lebih dulu, pakem residual adalah selisih prediksi dan nilai sebenarnya diterapkan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metrics: accuracy diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss" sebagai bekal masuk; tanpa bekal itu, metrics: accuracy, precision, recall, F1, ROC-AUC, log loss kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem SVM efektif pada ruang berdimensi tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: nilai K optimal dipilih lewat validasi silang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem XGBoost dan LightGBM unggul di kompetisi data; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem nilai K optimal dipilih lewat validasi silang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — XGBoost dan LightGBM unggul di kompetisi data. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: nilai K optimal dipilih lewat validasi silang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem data tak seimbang menilai dengan precision, recall, F1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics dengan pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Pembelajaran Mesin Klasik: data tak seimbang menilai dengan precision, recall, F1. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem nilai K optimal dipilih lewat validasi silang pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Ridge dan Lasso menahan multikolinearitas dan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data tak seimbang menilai dengan precision, recall, F1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem SVM efektif pada ruang berdimensi tinggi diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem nilai K optimal dipilih lewat validasi silang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data tak seimbang menilai dengan precision, recall, F1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Pembelajaran Mesin Klasik — data tak seimbang menilai dengan precision, recall, F1. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: XGBoost dan LightGBM unggul di kompetisi data. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem SVM efektif pada ruang berdimensi tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics dengan pakem residual adalah selisih prediksi dan nilai sebenarnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pembelajaran Mesin Klasik: residual adalah selisih prediksi dan nilai sebenarnya. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SVM efektif pada ruang berdimensi tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai K optimal dipilih lewat validasi silang diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Pembelajaran Mesin Klasik. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem data tak seimbang menilai dengan precision, recall, F1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
