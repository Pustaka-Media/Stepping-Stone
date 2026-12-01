<h1>RAG: Retrieval Augmented Generation</h1>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> RAG (retrieval: embedding, vector DB; augment; generate; aplikasi: knowledge base, enterprise AI, customer support); aplikasi di industri Indonesia. TIDAK membahas vector DB detail (dibahas di Buku 07-12, rumpun Basis Data NoSQL)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (embedding kalimat untuk temu kembali berbeda dari embedding token); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem embedding kalimat untuk temu kembali berbeda dari embedding token pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: RAG: Retrieval Augmented Generation untuk dipakai pada bab berikutnya, "Model teoretis untuk RAG (retrieval: embedding, vector DB". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Model teoretis untuk RAG (retrieval: embedding, vector DB</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB; Batas keabsahan dan kegagalan model RAG (retrieval: embedding, vector DB; Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB; Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk RAG (retrieval: embedding, vector DB sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian model teoretis untuk RAG (retrieval: embedding, vector DB. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai RAG (retrieval: embedding — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk RAG (retrieval: embedding, vector DB</li>
    <li>Pokok hubungan dasar RAG (retrieval: embedding pada subbab ini</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: RAG (retrieval: embedding, vector DB dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — RAG (retrieval: embedding; vector DB — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk RAG (retrieval: embedding, vector DB, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada RAG (retrieval: embedding, vector DB bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal RAG (retrieval: embedding, vector DB dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk RAG (retrieval: embedding, vector DB diambil kasus yang memuat RAG (retrieval: embedding, lalu RAG (retrieval: embedding, vector DB dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data RAG (retrieval: embedding dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga RAG (retrieval: embedding, vector DB harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk RAG (retrieval: embedding, vector DB. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, RAG (retrieval: embedding, vector DB meletakkan bekal bagi seluruh rangkaian model teoretis untuk RAG (retrieval: embedding, vector DB. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk RAG (retrieval: embedding, vector DB dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada RAG (retrieval: embedding, vector DB, kekeliruan khas pembaca adalah tertukar antara RAG (retrieval: embedding dan vector DB, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian model teoretis untuk RAG (retrieval: embedding, vector DB. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil RAG (retrieval: embedding dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk RAG (retrieval: embedding, vector DB</li>
    <li>Pokok kegagalan model RAG (retrieval: embedding pada subbab ini</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah RAG (retrieval: embedding, vector DB, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — RAG (retrieval: embedding; vector DB — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk RAG (retrieval: embedding, vector DB, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks RAG (retrieval: embedding, vector DB.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada RAG (retrieval: embedding, vector DB, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk RAG (retrieval: embedding, vector DB yang memuat RAG (retrieval: embedding: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada RAG (retrieval: embedding, vector DB baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada RAG (retrieval: embedding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada RAG (retrieval: embedding, vector DB, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk RAG (retrieval: embedding, vector DB dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian model teoretis untuk RAG (retrieval: embedding, vector DB. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil RAG (retrieval: embedding dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai RAG (retrieval: embedding dalam model teoretis untuk RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: RAG (retrieval: embedding, vector DB dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (RAG (retrieval: embedding; vector DB) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk RAG (retrieval: embedding, vector DB umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada RAG (retrieval: embedding, vector DB bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal RAG (retrieval: embedding, vector DB dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk RAG (retrieval: embedding, vector DB diambil kasus yang memuat RAG (retrieval: embedding, lalu RAG (retrieval: embedding, vector DB dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data RAG (retrieval: embedding dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga RAG (retrieval: embedding, vector DB harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk RAG (retrieval: embedding, vector DB dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada RAG (retrieval: embedding, vector DB, kekeliruan khas pembaca adalah tertukar antara RAG (retrieval: embedding dan vector DB, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian model teoretis untuk RAG (retrieval: embedding, vector DB. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai RAG (retrieval: embedding — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait RAG (retrieval: embedding dalam model teoretis untuk RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: RAG (retrieval: embedding, vector DB dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — RAG (retrieval: embedding; vector DB — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk RAG (retrieval: embedding, vector DB. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada RAG (retrieval: embedding, vector DB bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal RAG (retrieval: embedding, vector DB dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk RAG (retrieval: embedding, vector DB diambil kasus yang memuat RAG (retrieval: embedding, lalu RAG (retrieval: embedding, vector DB dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data RAG (retrieval: embedding dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga RAG (retrieval: embedding, vector DB harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk RAG (retrieval: embedding, vector DB dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk RAG (retrieval: embedding, vector DB dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian model teoretis untuk RAG (retrieval: embedding, vector DB. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai RAG (retrieval: embedding — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding dalam model teoretis untuk RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: RAG (retrieval: embedding, vector DB dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — RAG (retrieval: embedding; vector DB — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk RAG (retrieval: embedding, vector DB, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada RAG (retrieval: embedding, vector DB bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal RAG (retrieval: embedding, vector DB dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk RAG (retrieval: embedding, vector DB diambil kasus yang memuat RAG (retrieval: embedding, lalu RAG (retrieval: embedding, vector DB dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data RAG (retrieval: embedding dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga RAG (retrieval: embedding, vector DB harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Sintesis sementara mengenai RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk RAG (retrieval: embedding, vector DB dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian model teoretis untuk RAG (retrieval: embedding, vector DB. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai RAG (retrieval: embedding — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai RAG (retrieval: embedding dalam model teoretis untuk RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah RAG (retrieval: embedding, vector DB, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — RAG (retrieval: embedding; vector DB — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk RAG (retrieval: embedding, vector DB. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks RAG (retrieval: embedding, vector DB.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada RAG (retrieval: embedding, vector DB, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk RAG (retrieval: embedding, vector DB yang memuat RAG (retrieval: embedding: diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada RAG (retrieval: embedding, vector DB baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada RAG (retrieval: embedding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada RAG (retrieval: embedding, vector DB, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk RAG (retrieval: embedding, vector DB untuk dipakai pada bab berikutnya, "Pendalaman: generate". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pendalaman: generate</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian generate dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar generate; Salah tafsir yang lazim mengenai generate; Pertanyaan terbuka terkait generate. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: generate sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian generate dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian pendalaman: generate. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai generate — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian generate dalam pendalaman: generate</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: generate dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Unsur istilah yang menyusunnya (generate) diurai lebih dulu, sebab kekeliruan pada pendalaman: generate umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada generate bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal generate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: generate diambil kasus yang memuat generate, lalu generate dikerjakan mengikuti pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data generate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga generate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: generate. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, generate meletakkan bekal bagi seluruh rangkaian pendalaman: generate. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: generate dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian pendalaman: generate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok generate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: generate</li>
    <li>Pokok hubungan dasar generate pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah generate, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — generate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: generate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks generate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada generate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: generate yang memuat generate: diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada generate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada generate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada generate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: generate. Ruang subbab sebelumnya ("Pengertian generate dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian generate dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada generate ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (suhu dan top-p mengubah dekoding, bukan pengetahuan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian pendalaman: generate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok generate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai generate dalam pendalaman: generate</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti generate sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (generate) diurai lebih dulu, sebab kekeliruan pada pendalaman: generate umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur generate diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi generate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus generate dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada generate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data generate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang generate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: generate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar generate") dan subbab berikutnya ("Pertanyaan terbuka terkait generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil generate sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada generate rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: generate. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian pendalaman: generate. Pada akhir subbab, pembaca sanggup membedakan generate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: generate.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait generate dalam pendalaman: generate</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti generate sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — generate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: generate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur generate diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi generate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus generate dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada generate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data generate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang generate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: generate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai generate") dan subbab berikutnya ("Sejarah singkat pemahaman tentang generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil generate sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian pendalaman: generate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok generate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang generate dalam pendalaman: generate</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti generate sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (generate) diurai lebih dulu, sebab kekeliruan pada pendalaman: generate umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur generate diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi generate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus generate dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada generate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data generate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang generate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: generate. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait generate") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil generate sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian pendalaman: generate. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai generate — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam generate dalam pendalaman: generate</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah generate, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Istilah penyusunnya — generate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: generate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks generate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada generate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: generate yang memuat generate: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada generate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada generate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada generate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: generate. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang generate") dan subbab berikutnya ("Sintesis sementara mengenai generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian pendalaman: generate. Pada akhir subbab, pembaca sanggup membedakan generate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: generate.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai generate dalam pendalaman: generate</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti generate sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — generate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: generate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur generate diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi generate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus generate dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada generate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data generate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang generate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: generate. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: generate untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support)". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil generate sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui penerapan aplikasi: knowledge base, enterprise AI, customer support) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi: knowledge base, enterprise AI, customer support); Pertanyaan terbuka terkait aplikasi: knowledge base, enterprise AI, customer support); Sejarah singkat pemahaman tentang aplikasi: knowledge base, enterprise AI, customer support). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan aplikasi: knowledge base, enterprise AI, customer support) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support). Pada akhir subbab, pembaca sanggup membedakan aplikasi: knowledge base dari enterprise AI dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi: knowledge base dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Pokok customer support) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: knowledge base, enterprise AI, customer support) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi: knowledge base; enterprise AI; customer support) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: knowledge base, enterprise AI, customer support) bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: knowledge base, enterprise AI, customer support) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) diambil kasus yang memuat aplikasi: knowledge base, lalu aplikasi: knowledge base, enterprise AI, customer support) dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: knowledge base dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: knowledge base, enterprise AI, customer support) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: knowledge base, enterprise AI, customer support) meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi: knowledge base, enterprise AI, customer support)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: knowledge base, enterprise AI, customer support), kekeliruan khas pembaca adalah tertukar antara aplikasi: knowledge base dan enterprise AI, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi: knowledge base, enterprise AI, customer support)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support). Pada akhir subbab, pembaca sanggup membedakan aplikasi: knowledge base dari enterprise AI dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok kegagalan model aplikasi: knowledge base pada subbab ini</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: knowledge base, enterprise AI, customer support) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi: knowledge base; enterprise AI; customer support) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: knowledge base, enterprise AI, customer support) diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: knowledge base, enterprise AI, customer support) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: knowledge base dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada aplikasi: knowledge base, enterprise AI, customer support), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: knowledge base yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: knowledge base, enterprise AI, customer support) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi: knowledge base, enterprise AI, customer support) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi: knowledge base, enterprise AI, customer support) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi: knowledge base, enterprise AI, customer support) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi: knowledge base, enterprise AI, customer support)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: knowledge base, enterprise AI, customer support) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi: knowledge base, enterprise AI, customer support)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: knowledge base dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: knowledge base dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Pokok customer support) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: knowledge base, enterprise AI, customer support) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi: knowledge base; enterprise AI; customer support) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: knowledge base, enterprise AI, customer support) diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: knowledge base, enterprise AI, customer support) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: knowledge base dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada aplikasi: knowledge base, enterprise AI, customer support), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: knowledge base yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: knowledge base, enterprise AI, customer support) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi: knowledge base, enterprise AI, customer support)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi: knowledge base, enterprise AI, customer support)" sebagai bekal masuk; tanpa bekal itu, aplikasi: knowledge base, enterprise AI, customer support) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi: knowledge base, enterprise AI, customer support)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: knowledge base, enterprise AI, customer support) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi: knowledge base, enterprise AI, customer support)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: knowledge base tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: knowledge base dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Pokok customer support) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: knowledge base, enterprise AI, customer support) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (aplikasi: knowledge base; enterprise AI; customer support)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: knowledge base, enterprise AI, customer support) bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: knowledge base, enterprise AI, customer support) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) diambil kasus yang memuat aplikasi: knowledge base, lalu aplikasi: knowledge base, enterprise AI, customer support) dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: knowledge base dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: knowledge base, enterprise AI, customer support) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: knowledge base, enterprise AI, customer support)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi: knowledge base, enterprise AI, customer support)" sebagai bekal masuk; tanpa bekal itu, aplikasi: knowledge base, enterprise AI, customer support) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi: knowledge base, enterprise AI, customer support)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi: knowledge base, enterprise AI, customer support)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: knowledge base tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: knowledge base dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Pokok customer support) pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: knowledge base, enterprise AI, customer support), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (aplikasi: knowledge base; enterprise AI; customer support)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: knowledge base, enterprise AI, customer support).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) yang memuat aplikasi: knowledge base: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada aplikasi: knowledge base, enterprise AI, customer support) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: knowledge base diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: knowledge base, enterprise AI, customer support)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi: knowledge base, enterprise AI, customer support)" sebagai bekal masuk; tanpa bekal itu, aplikasi: knowledge base, enterprise AI, customer support) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi: knowledge base, enterprise AI, customer support)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: knowledge base, enterprise AI, customer support) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (prompt mengubah konteks; pralatih mengubah parameter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi: knowledge base, enterprise AI, customer support)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: knowledge base tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: knowledge base dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Pokok customer support) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: knowledge base, enterprise AI, customer support), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (aplikasi: knowledge base; enterprise AI; customer support)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: knowledge base, enterprise AI, customer support).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) yang memuat aplikasi: knowledge base: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada aplikasi: knowledge base, enterprise AI, customer support) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: knowledge base diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: knowledge base, enterprise AI, customer support)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi: knowledge base, enterprise AI, customer support)" sebagai bekal masuk; tanpa bekal itu, aplikasi: knowledge base, enterprise AI, customer support) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi: knowledge base, enterprise AI, customer support)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi: knowledge base, enterprise AI, customer support)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support). Pada akhir subbab, pembaca sanggup membedakan aplikasi: knowledge base dari enterprise AI dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: knowledge base dalam model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Pokok customer support) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: knowledge base, enterprise AI, customer support) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (aplikasi: knowledge base; enterprise AI; customer support)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: knowledge base, enterprise AI, customer support) bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: knowledge base, enterprise AI, customer support) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) diambil kasus yang memuat aplikasi: knowledge base, lalu aplikasi: knowledge base, enterprise AI, customer support) dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: knowledge base dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: knowledge base, enterprise AI, customer support) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi: knowledge base, enterprise AI, customer support)" sebagai bekal masuk; tanpa bekal itu, aplikasi: knowledge base, enterprise AI, customer support) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: knowledge base, enterprise AI, customer support) dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian aplikasi: knowledge base, enterprise AI, customer support) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi: knowledge base, enterprise AI, customer support); Sejarah singkat pemahaman tentang aplikasi: knowledge base, enterprise AI, customer support); Teknik pengukuran yang terkait dengan aplikasi: knowledge base, enterprise AI, customer support). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: knowledge base, enterprise AI, customer support) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support). Pada akhir subbab, pembaca sanggup membedakan aplikasi: knowledge base dari enterprise AI dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: knowledge base dalam salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Pokok customer support) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: knowledge base, enterprise AI, customer support), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (aplikasi: knowledge base; enterprise AI; customer support)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: knowledge base, enterprise AI, customer support).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support) yang memuat aplikasi: knowledge base: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada aplikasi: knowledge base, enterprise AI, customer support) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: knowledge base diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: knowledge base, enterprise AI, customer support) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi: knowledge base, enterprise AI, customer support)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi: knowledge base, enterprise AI, customer support)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: knowledge base — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok hubungan dasar aplikasi: knowledge base pada subbab ini</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: knowledge base, enterprise AI, customer support) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: knowledge base; enterprise AI; customer support) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: knowledge base, enterprise AI, customer support) diringkas oleh pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: knowledge base, enterprise AI, customer support) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: knowledge base dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada aplikasi: knowledge base, enterprise AI, customer support), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: knowledge base yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: knowledge base, enterprise AI, customer support) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support). Ruang subbab sebelumnya ("Pengertian aplikasi: knowledge base, enterprise AI, customer support) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi: knowledge base, enterprise AI, customer support) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi: knowledge base, enterprise AI, customer support) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi: knowledge base, enterprise AI, customer support)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: knowledge base, enterprise AI, customer support) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: knowledge base, enterprise AI, customer support) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang aplikasi: knowledge base, enterprise AI, customer support)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: knowledge base — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: knowledge base dalam salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Pokok customer support) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: knowledge base, enterprise AI, customer support) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi: knowledge base; enterprise AI; customer support) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: knowledge base, enterprise AI, customer support) diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: knowledge base, enterprise AI, customer support) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: knowledge base dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada aplikasi: knowledge base, enterprise AI, customer support), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: knowledge base yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: knowledge base, enterprise AI, customer support) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: knowledge base, enterprise AI, customer support)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi: knowledge base, enterprise AI, customer support)" sebagai bekal masuk; tanpa bekal itu, aplikasi: knowledge base, enterprise AI, customer support) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi: knowledge base, enterprise AI, customer support)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: knowledge base, enterprise AI, customer support) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi: knowledge base, enterprise AI, customer support)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support). Pada akhir subbab, pembaca sanggup membedakan aplikasi: knowledge base dari enterprise AI dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: knowledge base dalam salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Pokok customer support) pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: knowledge base, enterprise AI, customer support), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — aplikasi: knowledge base; enterprise AI; customer support) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: knowledge base, enterprise AI, customer support).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support) yang memuat aplikasi: knowledge base: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada aplikasi: knowledge base, enterprise AI, customer support) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: knowledge base diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: knowledge base, enterprise AI, customer support)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi: knowledge base, enterprise AI, customer support)" sebagai bekal masuk; tanpa bekal itu, aplikasi: knowledge base, enterprise AI, customer support) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi: knowledge base, enterprise AI, customer support)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: knowledge base, enterprise AI, customer support) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (embedding kalimat untuk temu kembali berbeda dari embedding token); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi: knowledge base, enterprise AI, customer support)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: knowledge base — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: knowledge base dalam salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Pokok customer support) pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: knowledge base, enterprise AI, customer support), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Unsur istilah yang menyusunnya (aplikasi: knowledge base; enterprise AI; customer support)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: knowledge base, enterprise AI, customer support).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support) yang memuat aplikasi: knowledge base: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada aplikasi: knowledge base, enterprise AI, customer support) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: knowledge base diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi: knowledge base, enterprise AI, customer support)" sebagai bekal masuk; tanpa bekal itu, aplikasi: knowledge base, enterprise AI, customer support) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang aplikasi: knowledge base, enterprise AI, customer support) untuk dipakai pada bab berikutnya, "Model teoretis untuk generate". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Model teoretis untuk generate</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar generate; Mekanisme generate langkah demi langkah; Bukti, data, dan contoh pendukung generate; Sejarah singkat pemahaman tentang generate. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk generate sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian model teoretis untuk generate. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai generate — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk generate</li>
    <li>Pokok hubungan dasar generate pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti generate sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (generate) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk generate umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur generate diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi generate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus generate dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada generate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data generate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang generate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk generate dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme generate langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, generate meletakkan bekal bagi seluruh rangkaian model teoretis untuk generate. Ke depan, hasilnya diteruskan ke "Mekanisme generate langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil generate sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada generate rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk generate. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme generate langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian model teoretis untuk generate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok generate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme generate langkah demi langkah dalam model teoretis untuk generate</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: generate dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — generate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk generate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada generate bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal generate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk generate diambil kasus yang memuat generate, lalu generate dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data generate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga generate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk generate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar generate") dan subbab berikutnya ("Bukti, data, dan contoh pendukung generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk generate dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada generate, kekeliruan khas pembaca adalah tertukar antara generate dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian model teoretis untuk generate. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil generate dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk generate</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung generate pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti generate sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (generate) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk generate umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur generate diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi generate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus generate dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada generate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data generate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang generate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk generate. Ruang subbab sebelumnya ("Mekanisme generate langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme generate langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil generate sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian model teoretis untuk generate. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil generate dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang generate dalam model teoretis untuk generate</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah generate, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — generate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk generate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks generate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada generate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk generate yang memuat generate: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada generate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada generate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada generate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk generate. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung generate") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian model teoretis untuk generate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok generate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan generate dalam model teoretis untuk generate</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti generate sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — generate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk generate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur generate diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi generate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus generate dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada generate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data generate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang generate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk generate. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang generate") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil generate sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada generate rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk generate. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem prompt mengubah konteks; pralatih mengubah parameter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian model teoretis untuk generate. Pada akhir subbab, pembaca sanggup membedakan generate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk generate.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam generate dalam model teoretis untuk generate</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: generate dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (generate) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk generate umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada generate bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal generate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk generate diambil kasus yang memuat generate, lalu generate dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data generate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga generate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk generate. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk generate untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami aplikasi di industri Indonesia". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk generate dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Perbandingan pendekatan dalam memahami aplikasi di industri Indonesia</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di industri Indonesia; Penerapan aplikasi di industri Indonesia pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi di industri Indonesia; Salah tafsir yang lazim mengenai aplikasi di industri Indonesia. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami aplikasi di industri Indonesia sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di industri Indonesia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri Indonesia secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di industri Indonesia. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri Indonesia — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia</li>
    <li>Pokok hubungan dasar aplikasi di industri Indonesia pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri Indonesia dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi di industri Indonesia — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri Indonesia bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri Indonesia dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi di industri Indonesia diambil kasus yang memuat aplikasi di industri Indonesia, lalu aplikasi di industri Indonesia dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri Indonesia dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri Indonesia harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi di industri Indonesia dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi di industri Indonesia pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri Indonesia meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami aplikasi di industri Indonesia. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri Indonesia pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi di industri Indonesia dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri Indonesia, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri Indonesia dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi di industri Indonesia pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri Indonesia secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di industri Indonesia. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri Indonesia tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri Indonesia pada kasus nyata dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri Indonesia dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri Indonesia — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi di industri Indonesia, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri Indonesia bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri Indonesia dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi di industri Indonesia diambil kasus yang memuat aplikasi di industri Indonesia, lalu aplikasi di industri Indonesia dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri Indonesia dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri Indonesia harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri Indonesia") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri Indonesia") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri Indonesia" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri Indonesia kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri Indonesia", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi di industri Indonesia dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri Indonesia, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri Indonesia dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di industri Indonesia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri Indonesia secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di industri Indonesia. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri Indonesia dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia</li>
    <li>Pokok kegagalan model aplikasi di industri Indonesia pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri Indonesia dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri Indonesia — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi di industri Indonesia, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri Indonesia bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri Indonesia dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi di industri Indonesia diambil kasus yang memuat aplikasi di industri Indonesia, lalu aplikasi di industri Indonesia dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri Indonesia dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri Indonesia harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia. Ruang subbab sebelumnya ("Penerapan aplikasi di industri Indonesia pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri Indonesia") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri Indonesia pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri Indonesia kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri Indonesia", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi di industri Indonesia dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di industri Indonesia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri Indonesia secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di industri Indonesia. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri Indonesia tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri Indonesia dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri Indonesia, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Unsur istilah yang menyusunnya (aplikasi di industri Indonesia) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami aplikasi di industri Indonesia umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri Indonesia.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri Indonesia, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi di industri Indonesia yang memuat aplikasi di industri Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada aplikasi di industri Indonesia baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri Indonesia, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri Indonesia") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri Indonesia") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri Indonesia" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri Indonesia kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri Indonesia", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri Indonesia ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (prompt mengubah konteks; pralatih mengubah parameter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi di industri Indonesia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri Indonesia secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di industri Indonesia. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri Indonesia dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri Indonesia dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri Indonesia, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri Indonesia — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi di industri Indonesia, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri Indonesia.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri Indonesia, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi di industri Indonesia yang memuat aplikasi di industri Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada aplikasi di industri Indonesia baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri Indonesia, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi di industri Indonesia dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri Indonesia") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri Indonesia") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri Indonesia" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri Indonesia kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri Indonesia", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di industri Indonesia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri Indonesia secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di industri Indonesia. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri Indonesia dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri Indonesia dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri Indonesia, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Unsur istilah yang menyusunnya (aplikasi di industri Indonesia) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami aplikasi di industri Indonesia umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri Indonesia.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri Indonesia, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi di industri Indonesia yang memuat aplikasi di industri Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada aplikasi di industri Indonesia baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri Indonesia, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri Indonesia") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri Indonesia") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri Indonesia" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri Indonesia kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri Indonesia", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi di industri Indonesia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri Indonesia secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di industri Indonesia. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri Indonesia — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri Indonesia dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri Indonesia dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (aplikasi di industri Indonesia) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami aplikasi di industri Indonesia umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri Indonesia bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri Indonesia dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi di industri Indonesia diambil kasus yang memuat aplikasi di industri Indonesia, lalu aplikasi di industri Indonesia dikerjakan mengikuti pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri Indonesia dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri Indonesia harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi di industri Indonesia. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri Indonesia") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi di industri Indonesia" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri Indonesia kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami aplikasi di industri Indonesia untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang augment". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi di industri Indonesia dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Batas keabsahan uraian tentang augment</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar augment; Mekanisme augment langkah demi langkah; Penerapan augment pada kasus nyata; Batas keabsahan dan kegagalan model augment. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang augment sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar augment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian batas keabsahan uraian tentang augment. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil augment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang augment</li>
    <li>Pokok hubungan dasar augment pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah augment, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Istilah penyusunnya — augment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang augment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks augment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada augment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang augment yang memuat augment: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada augment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada augment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada augment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang augment. Ruang subbab berikutnya ("Mekanisme augment langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, augment meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang augment. Ke depan, hasilnya diteruskan ke "Mekanisme augment langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada augment ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (embedding kalimat untuk temu kembali berbeda dari embedding token); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme augment langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian batas keabsahan uraian tentang augment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok augment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme augment langkah demi langkah dalam batas keabsahan uraian tentang augment</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti augment sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — augment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang augment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur augment diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi augment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus augment dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada augment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data augment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang augment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang augment. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar augment") dan subbab berikutnya ("Penerapan augment pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar augment" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan augment pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil augment sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada augment rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang augment. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem embedding kalimat untuk temu kembali berbeda dari embedding token, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan augment pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian batas keabsahan uraian tentang augment. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil augment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan augment pada kasus nyata dalam batas keabsahan uraian tentang augment</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: augment dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Istilah penyusunnya — augment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang augment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada augment bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal augment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang augment diambil kasus yang memuat augment, lalu augment dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data augment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga augment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang augment. Ruang subbab sebelumnya ("Mekanisme augment langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme augment langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model augment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang augment dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada augment, kekeliruan khas pembaca adalah tertukar antara augment dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model augment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian batas keabsahan uraian tentang augment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok augment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang augment</li>
    <li>Pokok kegagalan model augment pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: augment dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — augment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang augment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada augment bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal augment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang augment diambil kasus yang memuat augment, lalu augment dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data augment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga augment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang augment. Ruang subbab sebelumnya ("Penerapan augment pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan augment pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan augment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang augment dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan augment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian batas keabsahan uraian tentang augment. Pada akhir subbab, pembaca sanggup membedakan augment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang augment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan augment dalam batas keabsahan uraian tentang augment</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: augment dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (augment) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang augment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada augment bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal augment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang augment diambil kasus yang memuat augment, lalu augment dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data augment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga augment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang augment. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model augment") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model augment" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam augment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang augment dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada augment, kekeliruan khas pembaca adalah tertukar antara augment dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam augment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian batas keabsahan uraian tentang augment. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil augment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam augment dalam batas keabsahan uraian tentang augment</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: augment dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — augment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang augment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada augment bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal augment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang augment diambil kasus yang memuat augment, lalu augment dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data augment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga augment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang augment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan augment") dan subbab berikutnya ("Sintesis sementara mengenai augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan augment" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai augment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang augment dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai augment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian batas keabsahan uraian tentang augment. Pada akhir subbab, pembaca sanggup membedakan augment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang augment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai augment dalam batas keabsahan uraian tentang augment</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: augment dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — augment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang augment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada augment bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal augment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang augment diambil kasus yang memuat augment, lalu augment dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data augment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga augment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang augment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam augment" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang augment untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang augment dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian aplikasi: knowledge base, enterprise AI, customer support) dan kedudukannya dalam bab ini; Mekanisme aplikasi: knowledge base, enterprise AI, customer support) langkah demi langkah; Penerapan aplikasi: knowledge base, enterprise AI, customer support) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi: knowledge base, enterprise AI, customer support). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: knowledge base, enterprise AI, customer support) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: knowledge base tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: knowledge base dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Pokok customer support) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: knowledge base, enterprise AI, customer support), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (aplikasi: knowledge base; enterprise AI; customer support)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: knowledge base, enterprise AI, customer support).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support) yang memuat aplikasi: knowledge base: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada aplikasi: knowledge base, enterprise AI, customer support) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: knowledge base diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Ruang subbab berikutnya ("Mekanisme aplikasi: knowledge base, enterprise AI, customer support) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: knowledge base, enterprise AI, customer support) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi: knowledge base, enterprise AI, customer support) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi: knowledge base, enterprise AI, customer support) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Pada akhir subbab, pembaca sanggup membedakan aplikasi: knowledge base dari enterprise AI dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: knowledge base dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Pokok customer support) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: knowledge base, enterprise AI, customer support), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi: knowledge base; enterprise AI; customer support) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: knowledge base, enterprise AI, customer support).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support) yang memuat aplikasi: knowledge base: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada aplikasi: knowledge base, enterprise AI, customer support) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: knowledge base diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Ruang subbab sebelumnya ("Pengertian aplikasi: knowledge base, enterprise AI, customer support) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi: knowledge base, enterprise AI, customer support) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi: knowledge base, enterprise AI, customer support) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi: knowledge base, enterprise AI, customer support) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi: knowledge base, enterprise AI, customer support) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: knowledge base, enterprise AI, customer support) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (embedding kalimat untuk temu kembali berbeda dari embedding token); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi: knowledge base, enterprise AI, customer support) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: knowledge base — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi: knowledge base dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Pokok customer support) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: knowledge base, enterprise AI, customer support) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — aplikasi: knowledge base; enterprise AI; customer support) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: knowledge base, enterprise AI, customer support) diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: knowledge base, enterprise AI, customer support) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: knowledge base dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada aplikasi: knowledge base, enterprise AI, customer support), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: knowledge base yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: knowledge base, enterprise AI, customer support) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Ruang subbab sebelumnya ("Mekanisme aplikasi: knowledge base, enterprise AI, customer support) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi: knowledge base, enterprise AI, customer support) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi: knowledge base, enterprise AI, customer support) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi: knowledge base, enterprise AI, customer support)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: knowledge base, enterprise AI, customer support) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: knowledge base, enterprise AI, customer support) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem embedding kalimat untuk temu kembali berbeda dari embedding token, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi: knowledge base, enterprise AI, customer support)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: knowledge base — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok kegagalan model aplikasi: knowledge base pada subbab ini</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: knowledge base, enterprise AI, customer support) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — aplikasi: knowledge base; enterprise AI; customer support) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: knowledge base, enterprise AI, customer support) diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: knowledge base, enterprise AI, customer support) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: knowledge base dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada aplikasi: knowledge base, enterprise AI, customer support), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: knowledge base yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: knowledge base, enterprise AI, customer support) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Ruang subbab sebelumnya ("Penerapan aplikasi: knowledge base, enterprise AI, customer support) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi: knowledge base, enterprise AI, customer support) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi: knowledge base, enterprise AI, customer support) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi: knowledge base, enterprise AI, customer support)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: knowledge base, enterprise AI, customer support) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi: knowledge base, enterprise AI, customer support)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: knowledge base tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: knowledge base dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Pokok customer support) pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: knowledge base, enterprise AI, customer support) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Istilah penyusunnya — aplikasi: knowledge base; enterprise AI; customer support) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: knowledge base, enterprise AI, customer support) bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: knowledge base, enterprise AI, customer support) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support) diambil kasus yang memuat aplikasi: knowledge base, lalu aplikasi: knowledge base, enterprise AI, customer support) dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: knowledge base dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: knowledge base, enterprise AI, customer support) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi: knowledge base, enterprise AI, customer support)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi: knowledge base, enterprise AI, customer support)" sebagai bekal masuk; tanpa bekal itu, aplikasi: knowledge base, enterprise AI, customer support) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi: knowledge base, enterprise AI, customer support)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support) dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: knowledge base, enterprise AI, customer support), kekeliruan khas pembaca adalah tertukar antara aplikasi: knowledge base dan enterprise AI, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait aplikasi: knowledge base, enterprise AI, customer support)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: knowledge base, enterprise AI, customer support) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: knowledge base — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: knowledge base dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support)</li>
    <li>Pokok enterprise AI pada subbab ini</li>
    <li>Pokok customer support) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: knowledge base, enterprise AI, customer support), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: knowledge base; enterprise AI; customer support) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: knowledge base, enterprise AI, customer support).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support) yang memuat aplikasi: knowledge base: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada aplikasi: knowledge base, enterprise AI, customer support) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: knowledge base diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: knowledge base, enterprise AI, customer support), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: knowledge base, enterprise AI, customer support)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi: knowledge base, enterprise AI, customer support)" sebagai bekal masuk; tanpa bekal itu, aplikasi: knowledge base, enterprise AI, customer support) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi: knowledge base, enterprise AI, customer support) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai RAG (retrieval: embedding, vector DB". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Bukti dan data mengenai RAG (retrieval: embedding, vector DB</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB; Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB; Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB; Sejarah singkat pemahaman tentang RAG (retrieval: embedding, vector DB. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai RAG (retrieval: embedding, vector DB sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian bukti dan data mengenai RAG (retrieval: embedding, vector DB. Pada akhir subbab, pembaca sanggup membedakan RAG (retrieval: embedding dari vector DB dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung RAG (retrieval: embedding pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah RAG (retrieval: embedding, vector DB, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — RAG (retrieval: embedding; vector DB — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks RAG (retrieval: embedding, vector DB.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada RAG (retrieval: embedding, vector DB, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai RAG (retrieval: embedding, vector DB yang memuat RAG (retrieval: embedding: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada RAG (retrieval: embedding, vector DB baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada RAG (retrieval: embedding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada RAG (retrieval: embedding, vector DB, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, RAG (retrieval: embedding, vector DB meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai RAG (retrieval: embedding, vector DB. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian bukti dan data mengenai RAG (retrieval: embedding, vector DB. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil RAG (retrieval: embedding dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai RAG (retrieval: embedding dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: RAG (retrieval: embedding, vector DB dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (RAG (retrieval: embedding; vector DB) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai RAG (retrieval: embedding, vector DB umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada RAG (retrieval: embedding, vector DB bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal RAG (retrieval: embedding, vector DB dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai RAG (retrieval: embedding, vector DB diambil kasus yang memuat RAG (retrieval: embedding, lalu RAG (retrieval: embedding, vector DB dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data RAG (retrieval: embedding dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga RAG (retrieval: embedding, vector DB harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai RAG (retrieval: embedding, vector DB dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai RAG (retrieval: embedding, vector DB dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada RAG (retrieval: embedding, vector DB, kekeliruan khas pembaca adalah tertukar antara RAG (retrieval: embedding dan vector DB, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian bukti dan data mengenai RAG (retrieval: embedding, vector DB. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok RAG (retrieval: embedding tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait RAG (retrieval: embedding dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah RAG (retrieval: embedding, vector DB, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (RAG (retrieval: embedding; vector DB) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai RAG (retrieval: embedding, vector DB umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks RAG (retrieval: embedding, vector DB.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada RAG (retrieval: embedding, vector DB, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai RAG (retrieval: embedding, vector DB yang memuat RAG (retrieval: embedding: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada RAG (retrieval: embedding, vector DB baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada RAG (retrieval: embedding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada RAG (retrieval: embedding, vector DB, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Sejarah singkat pemahaman tentang RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian bukti dan data mengenai RAG (retrieval: embedding, vector DB. Pada akhir subbab, pembaca sanggup membedakan RAG (retrieval: embedding dari vector DB dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang RAG (retrieval: embedding dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti RAG (retrieval: embedding, vector DB sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — RAG (retrieval: embedding; vector DB — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai RAG (retrieval: embedding, vector DB, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur RAG (retrieval: embedding, vector DB diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi RAG (retrieval: embedding, vector DB pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus RAG (retrieval: embedding dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada RAG (retrieval: embedding, vector DB, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data RAG (retrieval: embedding yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang RAG (retrieval: embedding, vector DB dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil RAG (retrieval: embedding, vector DB sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian bukti dan data mengenai RAG (retrieval: embedding, vector DB. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil RAG (retrieval: embedding dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan RAG (retrieval: embedding dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: RAG (retrieval: embedding, vector DB dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — RAG (retrieval: embedding; vector DB — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada RAG (retrieval: embedding, vector DB bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal RAG (retrieval: embedding, vector DB dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai RAG (retrieval: embedding, vector DB diambil kasus yang memuat RAG (retrieval: embedding, lalu RAG (retrieval: embedding, vector DB dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data RAG (retrieval: embedding dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga RAG (retrieval: embedding, vector DB harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai RAG (retrieval: embedding, vector DB dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada RAG (retrieval: embedding, vector DB, kekeliruan khas pembaca adalah tertukar antara RAG (retrieval: embedding dan vector DB, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian bukti dan data mengenai RAG (retrieval: embedding, vector DB. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai RAG (retrieval: embedding — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti RAG (retrieval: embedding, vector DB sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — RAG (retrieval: embedding; vector DB — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai RAG (retrieval: embedding, vector DB, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur RAG (retrieval: embedding, vector DB diringkas oleh pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi RAG (retrieval: embedding, vector DB pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus RAG (retrieval: embedding dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada RAG (retrieval: embedding, vector DB, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data RAG (retrieval: embedding yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang RAG (retrieval: embedding, vector DB dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Sintesis sementara mengenai RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil RAG (retrieval: embedding, vector DB sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian bukti dan data mengenai RAG (retrieval: embedding, vector DB. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok RAG (retrieval: embedding tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai RAG (retrieval: embedding dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah RAG (retrieval: embedding, vector DB, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — RAG (retrieval: embedding; vector DB — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks RAG (retrieval: embedding, vector DB.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada RAG (retrieval: embedding, vector DB, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai RAG (retrieval: embedding, vector DB yang memuat RAG (retrieval: embedding: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada RAG (retrieval: embedding, vector DB baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada RAG (retrieval: embedding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada RAG (retrieval: embedding, vector DB, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai RAG (retrieval: embedding, vector DB untuk dipakai pada bab berikutnya, "Teknik analisis terkait RAG (retrieval: embedding, vector DB". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Teknik analisis terkait RAG (retrieval: embedding, vector DB</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian RAG (retrieval: embedding, vector DB dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB; Mekanisme RAG (retrieval: embedding, vector DB langkah demi langkah; Bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait RAG (retrieval: embedding, vector DB sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian RAG (retrieval: embedding, vector DB dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian teknik analisis terkait RAG (retrieval: embedding, vector DB. Pada akhir subbab, pembaca sanggup membedakan RAG (retrieval: embedding dari vector DB dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait RAG (retrieval: embedding, vector DB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian RAG (retrieval: embedding dalam teknik analisis terkait RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah RAG (retrieval: embedding, vector DB, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — RAG (retrieval: embedding; vector DB — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait RAG (retrieval: embedding, vector DB, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks RAG (retrieval: embedding, vector DB.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada RAG (retrieval: embedding, vector DB, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait RAG (retrieval: embedding, vector DB yang memuat RAG (retrieval: embedding: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada RAG (retrieval: embedding, vector DB baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada RAG (retrieval: embedding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada RAG (retrieval: embedding, vector DB, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait RAG (retrieval: embedding, vector DB. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, RAG (retrieval: embedding, vector DB meletakkan bekal bagi seluruh rangkaian teknik analisis terkait RAG (retrieval: embedding, vector DB. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian teknik analisis terkait RAG (retrieval: embedding, vector DB. Pada akhir subbab, pembaca sanggup membedakan RAG (retrieval: embedding dari vector DB dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait RAG (retrieval: embedding, vector DB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait RAG (retrieval: embedding, vector DB</li>
    <li>Pokok hubungan dasar RAG (retrieval: embedding pada subbab ini</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: RAG (retrieval: embedding, vector DB dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — RAG (retrieval: embedding; vector DB — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait RAG (retrieval: embedding, vector DB. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada RAG (retrieval: embedding, vector DB bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal RAG (retrieval: embedding, vector DB dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait RAG (retrieval: embedding, vector DB diambil kasus yang memuat RAG (retrieval: embedding, lalu RAG (retrieval: embedding, vector DB dikerjakan mengikuti pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data RAG (retrieval: embedding dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga RAG (retrieval: embedding, vector DB harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Pengertian RAG (retrieval: embedding, vector DB dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme RAG (retrieval: embedding, vector DB langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian RAG (retrieval: embedding, vector DB dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme RAG (retrieval: embedding, vector DB langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan teknik analisis terkait RAG (retrieval: embedding, vector DB dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada RAG (retrieval: embedding, vector DB, kekeliruan khas pembaca adalah tertukar antara RAG (retrieval: embedding dan vector DB, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme RAG (retrieval: embedding, vector DB langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian teknik analisis terkait RAG (retrieval: embedding, vector DB. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok RAG (retrieval: embedding tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme RAG (retrieval: embedding dalam teknik analisis terkait RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB langkah demi langkah pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: RAG (retrieval: embedding, vector DB dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (RAG (retrieval: embedding; vector DB) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait RAG (retrieval: embedding, vector DB umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada RAG (retrieval: embedding, vector DB bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal RAG (retrieval: embedding, vector DB dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait RAG (retrieval: embedding, vector DB diambil kasus yang memuat RAG (retrieval: embedding, lalu RAG (retrieval: embedding, vector DB dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data RAG (retrieval: embedding dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga RAG (retrieval: embedding, vector DB harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait RAG (retrieval: embedding, vector DB dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan teknik analisis terkait RAG (retrieval: embedding, vector DB dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada RAG (retrieval: embedding, vector DB, kekeliruan khas pembaca adalah tertukar antara RAG (retrieval: embedding dan vector DB, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian teknik analisis terkait RAG (retrieval: embedding, vector DB. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai RAG (retrieval: embedding — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait RAG (retrieval: embedding, vector DB</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung RAG (retrieval: embedding pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti RAG (retrieval: embedding, vector DB sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — RAG (retrieval: embedding; vector DB — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait RAG (retrieval: embedding, vector DB. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur RAG (retrieval: embedding, vector DB diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi RAG (retrieval: embedding, vector DB pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus RAG (retrieval: embedding dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada RAG (retrieval: embedding, vector DB, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data RAG (retrieval: embedding yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang RAG (retrieval: embedding, vector DB dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Mekanisme RAG (retrieval: embedding, vector DB langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme RAG (retrieval: embedding, vector DB langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil RAG (retrieval: embedding, vector DB sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian teknik analisis terkait RAG (retrieval: embedding, vector DB. Pada akhir subbab, pembaca sanggup membedakan RAG (retrieval: embedding dari vector DB dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait RAG (retrieval: embedding, vector DB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding dalam teknik analisis terkait RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti RAG (retrieval: embedding, vector DB sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (RAG (retrieval: embedding; vector DB) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait RAG (retrieval: embedding, vector DB umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur RAG (retrieval: embedding, vector DB diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi RAG (retrieval: embedding, vector DB pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus RAG (retrieval: embedding dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada RAG (retrieval: embedding, vector DB, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data RAG (retrieval: embedding yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang RAG (retrieval: embedding, vector DB dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait RAG (retrieval: embedding, vector DB untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil RAG (retrieval: embedding, vector DB sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB; Bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB; Penerapan RAG (retrieval: embedding, vector DB pada kasus nyata; Batas keabsahan dan kegagalan model RAG (retrieval: embedding, vector DB. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai RAG (retrieval: embedding — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB</li>
    <li>Pokok hubungan dasar RAG (retrieval: embedding pada subbab ini</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah RAG (retrieval: embedding, vector DB, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (RAG (retrieval: embedding; vector DB) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks RAG (retrieval: embedding, vector DB.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada RAG (retrieval: embedding, vector DB, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB yang memuat RAG (retrieval: embedding: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada RAG (retrieval: embedding, vector DB baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada RAG (retrieval: embedding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada RAG (retrieval: embedding, vector DB, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, RAG (retrieval: embedding, vector DB meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada RAG (retrieval: embedding, vector DB ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (50 token virtual menambah hanya 0,2 juta parameter Mistral-7B); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok RAG (retrieval: embedding tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung RAG (retrieval: embedding pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: RAG (retrieval: embedding, vector DB dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — RAG (retrieval: embedding; vector DB — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada RAG (retrieval: embedding, vector DB bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal RAG (retrieval: embedding, vector DB dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB diambil kasus yang memuat RAG (retrieval: embedding, lalu RAG (retrieval: embedding, vector DB dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data RAG (retrieval: embedding dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga RAG (retrieval: embedding, vector DB harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Penerapan RAG (retrieval: embedding, vector DB pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan RAG (retrieval: embedding, vector DB pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan RAG (retrieval: embedding, vector DB pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil RAG (retrieval: embedding dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan RAG (retrieval: embedding dalam batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada kasus nyata pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti RAG (retrieval: embedding, vector DB sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (RAG (retrieval: embedding; vector DB) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur RAG (retrieval: embedding, vector DB diringkas oleh pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi RAG (retrieval: embedding, vector DB pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus RAG (retrieval: embedding dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada RAG (retrieval: embedding, vector DB, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data RAG (retrieval: embedding yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang RAG (retrieval: embedding, vector DB dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Batas keabsahan dan kegagalan model RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil RAG (retrieval: embedding, vector DB sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada RAG (retrieval: embedding, vector DB rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok RAG (retrieval: embedding tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB</li>
    <li>Pokok kegagalan model RAG (retrieval: embedding pada subbab ini</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah RAG (retrieval: embedding, vector DB, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (RAG (retrieval: embedding; vector DB) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks RAG (retrieval: embedding, vector DB.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada RAG (retrieval: embedding, vector DB, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB yang memuat RAG (retrieval: embedding: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada RAG (retrieval: embedding, vector DB baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada RAG (retrieval: embedding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada RAG (retrieval: embedding, vector DB, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Penerapan RAG (retrieval: embedding, vector DB pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan RAG (retrieval: embedding, vector DB pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil RAG (retrieval: embedding dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai RAG (retrieval: embedding dalam batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: RAG (retrieval: embedding, vector DB dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (RAG (retrieval: embedding; vector DB) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada RAG (retrieval: embedding, vector DB bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal RAG (retrieval: embedding, vector DB dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB diambil kasus yang memuat RAG (retrieval: embedding, lalu RAG (retrieval: embedding, vector DB dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data RAG (retrieval: embedding dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga RAG (retrieval: embedding, vector DB harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada RAG (retrieval: embedding, vector DB, kekeliruan khas pembaca adalah tertukar antara RAG (retrieval: embedding dan vector DB, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB. Pada akhir subbab, pembaca sanggup membedakan RAG (retrieval: embedding dari vector DB dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait RAG (retrieval: embedding dalam batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti RAG (retrieval: embedding, vector DB sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — RAG (retrieval: embedding; vector DB — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur RAG (retrieval: embedding, vector DB diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi RAG (retrieval: embedding, vector DB pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus RAG (retrieval: embedding dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada RAG (retrieval: embedding, vector DB, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data RAG (retrieval: embedding yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang RAG (retrieval: embedding, vector DB dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang RAG (retrieval: embedding, vector DB untuk dipakai pada bab berikutnya, "Keterkaitan augment dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil RAG (retrieval: embedding, vector DB sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Keterkaitan augment dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui mekanisme augment langkah demi langkah; Penerapan augment pada kasus nyata; Batas keabsahan dan kegagalan model augment; Pertanyaan terbuka terkait augment. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan augment dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme augment langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian keterkaitan augment dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan augment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan augment dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme augment langkah demi langkah dalam keterkaitan augment dengan bahasan lain di buku ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah augment, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — augment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan augment dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks augment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada augment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan augment dengan bahasan lain di buku ini yang memuat augment: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada augment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada augment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada augment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan augment dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan augment pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, augment meletakkan bekal bagi seluruh rangkaian keterkaitan augment dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Penerapan augment pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada augment ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pralatih mempelajari prediksi token berikutnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan augment pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian keterkaitan augment dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil augment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan augment pada kasus nyata dalam keterkaitan augment dengan bahasan lain di buku ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: augment dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Unsur istilah yang menyusunnya (augment) diurai lebih dulu, sebab kekeliruan pada keterkaitan augment dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada augment bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal augment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan augment dengan bahasan lain di buku ini diambil kasus yang memuat augment, lalu augment dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data augment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga augment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan augment dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme augment langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme augment langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model augment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan augment dengan bahasan lain di buku ini dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada augment, kekeliruan khas pembaca adalah tertukar antara augment dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model augment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian keterkaitan augment dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan augment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan augment dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan augment dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model augment pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: augment dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — augment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan augment dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada augment bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal augment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan augment dengan bahasan lain di buku ini diambil kasus yang memuat augment, lalu augment dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data augment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga augment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan augment dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan augment pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan augment pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait augment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan augment dengan bahasan lain di buku ini dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait augment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian keterkaitan augment dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil augment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait augment dalam keterkaitan augment dengan bahasan lain di buku ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti augment sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — augment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan augment dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur augment diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi augment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus augment dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada augment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data augment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang augment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan augment dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model augment") dan subbab berikutnya ("Sejarah singkat pemahaman tentang augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model augment" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang augment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil augment sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang augment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian keterkaitan augment dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok augment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang augment dalam keterkaitan augment dengan bahasan lain di buku ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah augment, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (augment) diurai lebih dulu, sebab kekeliruan pada keterkaitan augment dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks augment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada augment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan augment dengan bahasan lain di buku ini yang memuat augment: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada augment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada augment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada augment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan augment dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait augment") dan subbab berikutnya ("Sintesis sementara mengenai augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait augment" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai augment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai augment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian keterkaitan augment dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan augment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan augment dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai augment dalam keterkaitan augment dengan bahasan lain di buku ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti augment sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Istilah penyusunnya — augment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan augment dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur augment diringkas oleh pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi augment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus augment dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada augment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data augment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang augment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan augment dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang augment" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan augment dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan generate". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil augment sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Contoh penerapan gagasan generate</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian generate dan kedudukannya dalam bab ini; Mekanisme generate langkah demi langkah; Penerapan generate pada kasus nyata; Batas keabsahan dan kegagalan model generate. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan generate sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian generate dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian contoh penerapan gagasan generate. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil generate dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian generate dalam contoh penerapan gagasan generate</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti generate sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Istilah penyusunnya — generate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan generate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur generate diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi generate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus generate dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada generate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data generate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang generate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan generate. Ruang subbab berikutnya ("Mekanisme generate langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, generate meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan generate. Ke depan, hasilnya diteruskan ke "Mekanisme generate langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil generate sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme generate langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian contoh penerapan gagasan generate. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil generate dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme generate langkah demi langkah dalam contoh penerapan gagasan generate</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah generate, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — generate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan generate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks generate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada generate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan generate yang memuat generate: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada generate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada generate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada generate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan generate. Ruang subbab sebelumnya ("Pengertian generate dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan generate pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian generate dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan generate pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada generate ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (50 token virtual menambah hanya 0,2 juta parameter Mistral-7B); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan generate pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian contoh penerapan gagasan generate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok generate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan generate pada kasus nyata dalam contoh penerapan gagasan generate</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah generate, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Unsur istilah yang menyusunnya (generate) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan generate umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks generate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada generate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan generate yang memuat generate: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada generate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada generate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada generate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan generate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme generate langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme generate langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada generate ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (embedding kalimat untuk temu kembali berbeda dari embedding token); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian contoh penerapan gagasan generate. Pada akhir subbab, pembaca sanggup membedakan generate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan generate.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan generate</li>
    <li>Pokok kegagalan model generate pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: generate dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — suhu dan top-p mengubah dekoding, bukan pengetahuan. Unsur istilah yang menyusunnya (generate) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan generate umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada generate bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal generate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan generate diambil kasus yang memuat generate, lalu generate dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data generate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga generate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan generate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan generate pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan generate pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan generate dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian contoh penerapan gagasan generate. Pada akhir subbab, pembaca sanggup membedakan generate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan generate.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai generate dalam contoh penerapan gagasan generate</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah generate, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — generate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan generate. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks generate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada generate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan generate yang memuat generate: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada generate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada generate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada generate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan generate. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model generate") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada generate ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (prompt mengubah konteks; pralatih mengubah parameter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian contoh penerapan gagasan generate. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai generate — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan generate dalam contoh penerapan gagasan generate</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: generate dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Pembaca dikenalkan pada kosakata pokoknya — generate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan generate, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada generate bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal generate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan generate diambil kasus yang memuat generate, lalu generate dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data generate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga generate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan generate. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai generate") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan generate dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada generate, kekeliruan khas pembaca adalah tertukar antara generate dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian contoh penerapan gagasan generate. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok generate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam generate dalam contoh penerapan gagasan generate</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti generate sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (generate) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan generate umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur generate diringkas oleh pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi generate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus generate dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada generate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data generate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang generate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan generate dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan generate untuk dipakai pada bab berikutnya, "Bukti dan data mengenai augment". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil generate sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Bukti dan data mengenai augment</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar augment; Mekanisme augment langkah demi langkah; Batas keabsahan dan kegagalan model augment; Pertanyaan terbuka terkait augment. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai augment sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar augment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian bukti dan data mengenai augment. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil augment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai augment</li>
    <li>Pokok hubungan dasar augment pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah augment, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — augment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai augment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks augment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada augment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai augment yang memuat augment: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada augment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada augment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada augment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai augment. Ruang subbab berikutnya ("Mekanisme augment langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, augment meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai augment. Ke depan, hasilnya diteruskan ke "Mekanisme augment langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada augment ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (suhu dan top-p mengubah dekoding, bukan pengetahuan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme augment langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian bukti dan data mengenai augment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok augment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme augment langkah demi langkah dalam bukti dan data mengenai augment</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: augment dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (augment) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai augment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada augment bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal augment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai augment diambil kasus yang memuat augment, lalu augment dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data augment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga augment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai augment. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar augment") dan subbab berikutnya ("Batas keabsahan dan kegagalan model augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar augment" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model augment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai augment dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada augment, kekeliruan khas pembaca adalah tertukar antara augment dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model augment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian bukti dan data mengenai augment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai augment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai augment</li>
    <li>Pokok kegagalan model augment pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti augment sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (augment) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai augment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur augment diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi augment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus augment dari awal sampai akhir: rumusan soal, penerapan pakem embedding kalimat untuk temu kembali berbeda dari embedding token pada augment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data augment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang augment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai augment. Ruang subbab sebelumnya ("Mekanisme augment langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme augment langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait augment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil augment sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait augment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian bukti dan data mengenai augment. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil augment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait augment dalam bukti dan data mengenai augment</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti augment sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — augment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai augment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur augment diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi augment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus augment dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada augment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data augment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang augment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai augment. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model augment") dan subbab berikutnya ("Sejarah singkat pemahaman tentang augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model augment" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang augment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil augment sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang augment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian bukti dan data mengenai augment. Pada akhir subbab, pembaca sanggup membedakan augment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai augment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang augment dalam bukti dan data mengenai augment</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: augment dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — augment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai augment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada augment bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal augment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai augment diambil kasus yang memuat augment, lalu augment dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data augment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga augment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai augment. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait augment") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait augment" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan augment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai augment dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan augment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian bukti dan data mengenai augment. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil augment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan augment dalam bukti dan data mengenai augment</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: augment dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Istilah penyusunnya — augment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai augment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada augment bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal augment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai augment diambil kasus yang memuat augment, lalu augment dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data augment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga augment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai augment. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang augment") dan subbab berikutnya ("Sintesis sementara mengenai augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang augment" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai augment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai augment dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada augment, kekeliruan khas pembaca adalah tertukar antara augment dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai augment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan augment secara tepat dalam rangkaian bukti dan data mengenai augment. Pada akhir subbab, pembaca sanggup membedakan augment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai augment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai augment dalam bukti dan data mengenai augment</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti augment sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — augment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai augment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur augment diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi augment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus augment dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada augment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data augment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang augment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai augment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan augment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan augment" sebagai bekal masuk; tanpa bekal itu, augment kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai augment untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil augment sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian RAG (retrieval: embedding, vector DB dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB; Teknik pengukuran yang terkait dengan RAG (retrieval: embedding, vector DB; Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian RAG (retrieval: embedding, vector DB dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB. Pada akhir subbab, pembaca sanggup membedakan RAG (retrieval: embedding dari vector DB dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian RAG (retrieval: embedding dalam parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah RAG (retrieval: embedding, vector DB, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — RAG (retrieval: embedding; vector DB — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks RAG (retrieval: embedding, vector DB.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada RAG (retrieval: embedding, vector DB, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB yang memuat RAG (retrieval: embedding: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada RAG (retrieval: embedding, vector DB baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada RAG (retrieval: embedding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada RAG (retrieval: embedding, vector DB, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, RAG (retrieval: embedding, vector DB meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil RAG (retrieval: embedding dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB</li>
    <li>Pokok hubungan dasar RAG (retrieval: embedding pada subbab ini</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah RAG (retrieval: embedding, vector DB, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (RAG (retrieval: embedding; vector DB) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks RAG (retrieval: embedding, vector DB.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada RAG (retrieval: embedding, vector DB, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB yang memuat RAG (retrieval: embedding: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada RAG (retrieval: embedding, vector DB baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada RAG (retrieval: embedding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada RAG (retrieval: embedding, vector DB, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Pengertian RAG (retrieval: embedding, vector DB dan kedudukannya dalam bab ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian RAG (retrieval: embedding, vector DB dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada RAG (retrieval: embedding, vector DB ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (embedding kalimat untuk temu kembali berbeda dari embedding token); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil RAG (retrieval: embedding dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan RAG (retrieval: embedding dalam parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: RAG (retrieval: embedding, vector DB dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — RAG (retrieval: embedding; vector DB — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada RAG (retrieval: embedding, vector DB bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal RAG (retrieval: embedding, vector DB dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB diambil kasus yang memuat RAG (retrieval: embedding, lalu RAG (retrieval: embedding, vector DB dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data RAG (retrieval: embedding dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga RAG (retrieval: embedding, vector DB harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada RAG (retrieval: embedding, vector DB, kekeliruan khas pembaca adalah tertukar antara RAG (retrieval: embedding dan vector DB, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok RAG (retrieval: embedding tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding dalam parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti RAG (retrieval: embedding, vector DB sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (RAG (retrieval: embedding; vector DB) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur RAG (retrieval: embedding, vector DB diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi RAG (retrieval: embedding, vector DB pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus RAG (retrieval: embedding dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada RAG (retrieval: embedding, vector DB, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data RAG (retrieval: embedding yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang RAG (retrieval: embedding, vector DB dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Sintesis sementara mengenai RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil RAG (retrieval: embedding, vector DB sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok RAG (retrieval: embedding tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai RAG (retrieval: embedding dalam parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti RAG (retrieval: embedding, vector DB sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — RAG (retrieval: embedding; vector DB — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur RAG (retrieval: embedding, vector DB diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi RAG (retrieval: embedding, vector DB pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus RAG (retrieval: embedding dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada RAG (retrieval: embedding, vector DB, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data RAG (retrieval: embedding yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang RAG (retrieval: embedding, vector DB dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada RAG (retrieval: embedding, vector DB untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil RAG (retrieval: embedding, vector DB sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui mekanisme RAG (retrieval: embedding, vector DB langkah demi langkah; Penerapan RAG (retrieval: embedding, vector DB pada kasus nyata; Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB; Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme RAG (retrieval: embedding, vector DB langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil RAG (retrieval: embedding dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme RAG (retrieval: embedding dalam sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah RAG (retrieval: embedding, vector DB, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — RAG (retrieval: embedding; vector DB — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks RAG (retrieval: embedding, vector DB.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada RAG (retrieval: embedding, vector DB, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB yang memuat RAG (retrieval: embedding: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada RAG (retrieval: embedding, vector DB baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada RAG (retrieval: embedding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada RAG (retrieval: embedding, vector DB, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB. Ruang subbab berikutnya ("Penerapan RAG (retrieval: embedding, vector DB pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, RAG (retrieval: embedding, vector DB meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB. Ke depan, hasilnya diteruskan ke "Penerapan RAG (retrieval: embedding, vector DB pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada RAG (retrieval: embedding, vector DB ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (suhu dan top-p mengubah dekoding, bukan pengetahuan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan RAG (retrieval: embedding, vector DB pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil RAG (retrieval: embedding dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan RAG (retrieval: embedding dalam sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada kasus nyata pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti RAG (retrieval: embedding, vector DB sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (RAG (retrieval: embedding; vector DB) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur RAG (retrieval: embedding, vector DB diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi RAG (retrieval: embedding, vector DB pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus RAG (retrieval: embedding dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada RAG (retrieval: embedding, vector DB, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data RAG (retrieval: embedding yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang RAG (retrieval: embedding, vector DB dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme RAG (retrieval: embedding, vector DB langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme RAG (retrieval: embedding, vector DB langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil RAG (retrieval: embedding, vector DB sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada RAG (retrieval: embedding, vector DB rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pralatih mempelajari prediksi token berikutnya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok RAG (retrieval: embedding tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai RAG (retrieval: embedding dalam sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah RAG (retrieval: embedding, vector DB, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — RAG (retrieval: embedding; vector DB — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks RAG (retrieval: embedding, vector DB.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada RAG (retrieval: embedding, vector DB, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB yang memuat RAG (retrieval: embedding: diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada RAG (retrieval: embedding, vector DB baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada RAG (retrieval: embedding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada RAG (retrieval: embedding, vector DB, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Penerapan RAG (retrieval: embedding, vector DB pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan RAG (retrieval: embedding, vector DB pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada RAG (retrieval: embedding, vector DB ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (halusinasi adalah masalah keandalan sistem, bukan sekadar model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil RAG (retrieval: embedding dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait RAG (retrieval: embedding dalam sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti RAG (retrieval: embedding, vector DB sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (RAG (retrieval: embedding; vector DB) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur RAG (retrieval: embedding, vector DB diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi RAG (retrieval: embedding, vector DB pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus RAG (retrieval: embedding dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada RAG (retrieval: embedding, vector DB, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data RAG (retrieval: embedding yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang RAG (retrieval: embedding, vector DB dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB") dan subbab berikutnya ("Sejarah singkat pemahaman tentang RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang RAG (retrieval: embedding, vector DB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil RAG (retrieval: embedding, vector DB sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang RAG (retrieval: embedding, vector DB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan RAG (retrieval: embedding, vector DB secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB. Pada akhir subbab, pembaca sanggup membedakan RAG (retrieval: embedding dari vector DB dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang RAG (retrieval: embedding dalam sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB</li>
    <li>Pokok vector DB pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti RAG (retrieval: embedding, vector DB sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — RAG (retrieval: embedding; vector DB — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur RAG (retrieval: embedding, vector DB diringkas oleh pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi RAG (retrieval: embedding, vector DB pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus RAG (retrieval: embedding dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada RAG (retrieval: embedding, vector DB, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data RAG (retrieval: embedding yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang RAG (retrieval: embedding, vector DB dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait RAG (retrieval: embedding, vector DB" sebagai bekal masuk; tanpa bekal itu, RAG (retrieval: embedding, vector DB kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang RAG (retrieval: embedding, vector DB untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan aplikasi di industri Indonesia". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil RAG (retrieval: embedding, vector DB sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Contoh penerapan gagasan aplikasi di industri Indonesia</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian aplikasi di industri Indonesia dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi di industri Indonesia; Salah tafsir yang lazim mengenai aplikasi di industri Indonesia; Sejarah singkat pemahaman tentang aplikasi di industri Indonesia. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aplikasi di industri Indonesia sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri Indonesia dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri Indonesia secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di industri Indonesia. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri Indonesia dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri Indonesia dalam contoh penerapan gagasan aplikasi di industri Indonesia</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri Indonesia sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi di industri Indonesia — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi di industri Indonesia. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri Indonesia diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri Indonesia pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri Indonesia dari awal sampai akhir: rumusan soal, penerapan pakem embedding kalimat untuk temu kembali berbeda dari embedding token pada aplikasi di industri Indonesia, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri Indonesia yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri Indonesia dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi di industri Indonesia dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri Indonesia") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri Indonesia meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan aplikasi di industri Indonesia. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di industri Indonesia", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri Indonesia sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di industri Indonesia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri Indonesia secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di industri Indonesia. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri Indonesia tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan aplikasi di industri Indonesia</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri Indonesia pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri Indonesia, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — aplikasi di industri Indonesia — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi di industri Indonesia. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri Indonesia.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri Indonesia, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi di industri Indonesia yang memuat aplikasi di industri Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada aplikasi di industri Indonesia baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri Indonesia, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi di industri Indonesia dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi di industri Indonesia dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri Indonesia") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri Indonesia dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri Indonesia kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri Indonesia", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di industri Indonesia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri Indonesia secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di industri Indonesia. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri Indonesia dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri Indonesia dalam contoh penerapan gagasan aplikasi di industri Indonesia</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri Indonesia sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Istilah penyusunnya — aplikasi di industri Indonesia — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi di industri Indonesia. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri Indonesia diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri Indonesia pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri Indonesia dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada aplikasi di industri Indonesia, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri Indonesia yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri Indonesia dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi di industri Indonesia. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri Indonesia") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri Indonesia") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri Indonesia" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri Indonesia kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri Indonesia", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri Indonesia sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri Indonesia rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan aplikasi di industri Indonesia. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem embedding kalimat untuk temu kembali berbeda dari embedding token, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di industri Indonesia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri Indonesia secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di industri Indonesia. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri Indonesia dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi di industri Indonesia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri Indonesia dalam contoh penerapan gagasan aplikasi di industri Indonesia</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri Indonesia, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Istilah penyusunnya — aplikasi di industri Indonesia — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi di industri Indonesia. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri Indonesia.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri Indonesia, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi di industri Indonesia yang memuat aplikasi di industri Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada aplikasi di industri Indonesia baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri Indonesia, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi di industri Indonesia. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri Indonesia") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri Indonesia") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri Indonesia" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri Indonesia kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri Indonesia", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi di industri Indonesia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri Indonesia secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di industri Indonesia. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri Indonesia dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi di industri Indonesia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri Indonesia dalam contoh penerapan gagasan aplikasi di industri Indonesia</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri Indonesia, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri Indonesia — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi di industri Indonesia, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri Indonesia.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri Indonesia, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi di industri Indonesia yang memuat aplikasi di industri Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada aplikasi di industri Indonesia baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri Indonesia, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi di industri Indonesia dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri Indonesia") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri Indonesia" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri Indonesia kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan aplikasi di industri Indonesia untuk dipakai pada bab berikutnya, "Keterkaitan generate dengan bahasan lain di buku ini". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Keterkaitan generate dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui bukti, data, dan contoh pendukung generate; Batas keabsahan dan kegagalan model generate; Salah tafsir yang lazim mengenai generate; Teknik pengukuran yang terkait dengan generate. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan generate dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian keterkaitan generate dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil generate dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan generate dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung generate pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti generate sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Istilah penyusunnya — generate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan generate dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur generate diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi generate pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus generate dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada generate, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data generate yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang generate dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan generate dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, generate meletakkan bekal bagi seluruh rangkaian keterkaitan generate dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil generate sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian keterkaitan generate dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan generate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan generate dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan generate dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model generate pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: generate dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Unsur istilah yang menyusunnya (generate) diurai lebih dulu, sebab kekeliruan pada keterkaitan generate dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada generate bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal generate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan generate dengan bahasan lain di buku ini diambil kasus yang memuat generate, lalu generate dikerjakan mengikuti pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data generate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga generate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan generate dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung generate") dan subbab berikutnya ("Salah tafsir yang lazim mengenai generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan generate dengan bahasan lain di buku ini dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian keterkaitan generate dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan generate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan generate dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai generate dalam keterkaitan generate dengan bahasan lain di buku ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah generate, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — generate — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan generate dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks generate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada generate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan generate dengan bahasan lain di buku ini yang memuat generate: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada generate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada generate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada generate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan generate dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model generate") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada generate ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (suhu dan top-p mengubah dekoding, bukan pengetahuan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian keterkaitan generate dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai generate — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan generate dalam keterkaitan generate dengan bahasan lain di buku ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah generate, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Istilah penyusunnya — generate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan generate dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks generate.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada generate, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan generate dengan bahasan lain di buku ini yang memuat generate: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada generate baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada generate diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada generate, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan generate dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai generate") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada generate ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (embedding kalimat untuk temu kembali berbeda dari embedding token); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian keterkaitan generate dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok generate tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam generate dalam keterkaitan generate dengan bahasan lain di buku ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: generate dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (generate) diurai lebih dulu, sebab kekeliruan pada keterkaitan generate dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada generate bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal generate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan generate dengan bahasan lain di buku ini diambil kasus yang memuat generate, lalu generate dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data generate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga generate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan generate dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan generate") dan subbab berikutnya ("Sintesis sementara mengenai generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai generate", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan generate dengan bahasan lain di buku ini dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai generate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan generate secara tepat dalam rangkaian keterkaitan generate dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan generate dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan generate dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai generate dalam keterkaitan generate dengan bahasan lain di buku ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: generate dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — generate — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan generate dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada generate bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal generate dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan generate dengan bahasan lain di buku ini diambil kasus yang memuat generate, lalu generate dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data generate dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga generate harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan generate dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam generate") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam generate" sebagai bekal masuk; tanpa bekal itu, generate kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan generate dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan generate dengan bahasan lain di buku ini dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "RAG: Retrieval Augmented Generation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pralatih mempelajari prediksi token berikutnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Model Bahasa Besar dan AI Generatif. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: RAG: Retrieval Augmented Generation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>
