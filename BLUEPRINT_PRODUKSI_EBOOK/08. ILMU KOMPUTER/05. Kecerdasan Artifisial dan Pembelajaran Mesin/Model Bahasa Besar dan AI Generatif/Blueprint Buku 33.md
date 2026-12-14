<h1>Fine-Tuning LLM: LoRA dan QLoRA</h1>

<h2>Daftar Bab Buku 33</h2>

<p><strong>Batas Cakupan:</strong> Fine-tuning LLM (LoRA, QLoRA, PEFT; dataset preparation; aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); aplikasi di industri. TIDAK membahas prompt engineering (dibahas di Buku 31)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — suhu dan top-p mengubah dekoding, bukan pengetahuan. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA untuk dipakai pada bab berikutnya, "Aplikasi di industri". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di industri; Mekanisme aplikasi di industri langkah demi langkah; Penerapan aplikasi di industri pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam aplikasi di industri</li>
    <li>Pokok hubungan dasar aplikasi di industri pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi di industri langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri meletakkan bekal bagi seluruh rangkaian aplikasi di industri. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di industri langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (prompt mengubah konteks; pralatih mengubah parameter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di industri langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian aplikasi di industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri langkah demi langkah dalam aplikasi di industri</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — suhu dan top-p mengubah dekoding, bukan pengetahuan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri") dan subbab berikutnya ("Penerapan aplikasi di industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan aplikasi di industri dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri pada kasus nyata dalam aplikasi di industri</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di industri. Ruang subbab sebelumnya ("Mekanisme aplikasi di industri langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di industri langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan aplikasi di industri dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri dalam aplikasi di industri</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di industri. Ruang subbab sebelumnya ("Penerapan aplikasi di industri pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan aplikasi di industri dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri dalam aplikasi di industri</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem embedding kalimat untuk temu kembali berbeda dari embedding token pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di industri. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri dalam aplikasi di industri</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di industri. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi di industri untuk dipakai pada bab berikutnya, "Mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini; Mekanisme fine-tuning LLM (LoRA, QLoRA, PEFT langkah demi langkah; Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT; Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Pada akhir subbab, pembaca sanggup membedakan fine-tuning LLM (LoRA dari QLoRA dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fine-tuning LLM (LoRA dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fine-tuning LLM (LoRA, QLoRA, PEFT dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — suhu dan top-p mengubah dekoding, bukan pengetahuan. Pembaca dikenalkan pada kosakata pokoknya — fine-tuning LLM (LoRA; QLoRA; PEFT — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fine-tuning LLM (LoRA, QLoRA, PEFT bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fine-tuning LLM (LoRA, QLoRA, PEFT dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT diambil kasus yang memuat fine-tuning LLM (LoRA, lalu fine-tuning LLM (LoRA, QLoRA, PEFT dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fine-tuning LLM (LoRA dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fine-tuning LLM (LoRA, QLoRA, PEFT harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab berikutnya ("Mekanisme fine-tuning LLM (LoRA, QLoRA, PEFT langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fine-tuning LLM (LoRA, QLoRA, PEFT meletakkan bekal bagi seluruh rangkaian mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Ke depan, hasilnya diteruskan ke "Mekanisme fine-tuning LLM (LoRA, QLoRA, PEFT langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme fine-tuning LLM (LoRA, QLoRA, PEFT langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fine-tuning LLM (LoRA — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme fine-tuning LLM (LoRA dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT langkah demi langkah pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fine-tuning LLM (LoRA, QLoRA, PEFT, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Pembaca dikenalkan pada kosakata pokoknya — fine-tuning LLM (LoRA; QLoRA; PEFT — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fine-tuning LLM (LoRA, QLoRA, PEFT.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT yang memuat fine-tuning LLM (LoRA: diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada fine-tuning LLM (LoRA, QLoRA, PEFT baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fine-tuning LLM (LoRA diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fine-tuning LLM (LoRA, QLoRA, PEFT ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pralatih mempelajari prediksi token berikutnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fine-tuning LLM (LoRA tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fine-tuning LLM (LoRA dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fine-tuning LLM (LoRA, QLoRA, PEFT dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Unsur istilah yang menyusunnya (fine-tuning LLM (LoRA; QLoRA; PEFT) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fine-tuning LLM (LoRA, QLoRA, PEFT bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fine-tuning LLM (LoRA, QLoRA, PEFT dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT diambil kasus yang memuat fine-tuning LLM (LoRA, lalu fine-tuning LLM (LoRA, QLoRA, PEFT dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fine-tuning LLM (LoRA dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fine-tuning LLM (LoRA, QLoRA, PEFT harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme fine-tuning LLM (LoRA, QLoRA, PEFT langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme fine-tuning LLM (LoRA, QLoRA, PEFT langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fine-tuning LLM (LoRA, QLoRA, PEFT, kekeliruan khas pembaca adalah tertukar antara fine-tuning LLM (LoRA dan QLoRA, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fine-tuning LLM (LoRA tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fine-tuning LLM (LoRA dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fine-tuning LLM (LoRA, QLoRA, PEFT sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — fine-tuning LLM (LoRA; QLoRA; PEFT — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fine-tuning LLM (LoRA, QLoRA, PEFT diringkas oleh pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fine-tuning LLM (LoRA, QLoRA, PEFT pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fine-tuning LLM (LoRA dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada fine-tuning LLM (LoRA, QLoRA, PEFT, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fine-tuning LLM (LoRA yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fine-tuning LLM (LoRA, QLoRA, PEFT dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fine-tuning LLM (LoRA, QLoRA, PEFT sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fine-tuning LLM (LoRA dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fine-tuning LLM (LoRA, QLoRA, PEFT, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Unsur istilah yang menyusunnya (fine-tuning LLM (LoRA; QLoRA; PEFT) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fine-tuning LLM (LoRA, QLoRA, PEFT.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT yang memuat fine-tuning LLM (LoRA: diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada fine-tuning LLM (LoRA, QLoRA, PEFT baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fine-tuning LLM (LoRA diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Sintesis sementara mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fine-tuning LLM (LoRA tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fine-tuning LLM (LoRA dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fine-tuning LLM (LoRA, QLoRA, PEFT, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Pembaca dikenalkan pada kosakata pokoknya — fine-tuning LLM (LoRA; QLoRA; PEFT — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fine-tuning LLM (LoRA, QLoRA, PEFT.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT yang memuat fine-tuning LLM (LoRA: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada fine-tuning LLM (LoRA, QLoRA, PEFT baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fine-tuning LLM (LoRA diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan dataset preparation". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Contoh penerapan gagasan dataset preparation</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui mekanisme dataset preparation langkah demi langkah; Batas keabsahan dan kegagalan model dataset preparation; Salah tafsir yang lazim mengenai dataset preparation; Perbandingan dengan pendekatan lain dalam dataset preparation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan dataset preparation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme dataset preparation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian contoh penerapan gagasan dataset preparation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dataset preparation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme dataset preparation langkah demi langkah dalam contoh penerapan gagasan dataset preparation</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dataset preparation dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — dataset preparation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan dataset preparation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dataset preparation bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dataset preparation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan dataset preparation diambil kasus yang memuat dataset preparation, lalu dataset preparation dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dataset preparation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dataset preparation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan dataset preparation. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, dataset preparation meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan dataset preparation. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan dataset preparation dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada dataset preparation, kekeliruan khas pembaca adalah tertukar antara dataset preparation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian contoh penerapan gagasan dataset preparation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dataset preparation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan dataset preparation</li>
    <li>Pokok kegagalan model dataset preparation pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dataset preparation dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (dataset preparation) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan dataset preparation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dataset preparation bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dataset preparation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan dataset preparation diambil kasus yang memuat dataset preparation, lalu dataset preparation dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dataset preparation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dataset preparation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan dataset preparation. Ruang subbab sebelumnya ("Mekanisme dataset preparation langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme dataset preparation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan dataset preparation dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian contoh penerapan gagasan dataset preparation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dataset preparation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai dataset preparation dalam contoh penerapan gagasan dataset preparation</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dataset preparation sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — dataset preparation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan dataset preparation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dataset preparation diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dataset preparation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dataset preparation dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada dataset preparation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dataset preparation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dataset preparation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan dataset preparation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model dataset preparation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model dataset preparation" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dataset preparation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada dataset preparation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan dataset preparation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pralatih mempelajari prediksi token berikutnya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian contoh penerapan gagasan dataset preparation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dataset preparation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam dataset preparation dalam contoh penerapan gagasan dataset preparation</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dataset preparation, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — dataset preparation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan dataset preparation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dataset preparation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dataset preparation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan dataset preparation yang memuat dataset preparation: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada dataset preparation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dataset preparation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dataset preparation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan dataset preparation. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai dataset preparation") dan subbab berikutnya ("Sintesis sementara mengenai dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai dataset preparation" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian contoh penerapan gagasan dataset preparation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil dataset preparation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai dataset preparation dalam contoh penerapan gagasan dataset preparation</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dataset preparation sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (dataset preparation) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan dataset preparation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dataset preparation diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dataset preparation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dataset preparation dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada dataset preparation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dataset preparation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dataset preparation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan dataset preparation. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam dataset preparation" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan dataset preparation untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi di industri". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dataset preparation sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bukti dan data mengenai aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian aplikasi di industri dan kedudukannya dalam bab ini; Mekanisme aplikasi di industri langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi di industri; Pertanyaan terbuka terkait aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi di industri langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi di industri. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di industri langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi di industri dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di industri langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri langkah demi langkah dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem embedding kalimat untuk temu kembali berbeda dari embedding token pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi di industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai aplikasi di industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Pokok kegagalan model aplikasi di industri pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Mekanisme aplikasi di industri langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di industri langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi di industri dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi di industri dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi di industri untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini; Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata; Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT; Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fine-tuning LLM (LoRA dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fine-tuning LLM (LoRA dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fine-tuning LLM (LoRA, QLoRA, PEFT, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Pembaca dikenalkan pada kosakata pokoknya — fine-tuning LLM (LoRA; QLoRA; PEFT — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fine-tuning LLM (LoRA, QLoRA, PEFT.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT yang memuat fine-tuning LLM (LoRA: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada fine-tuning LLM (LoRA, QLoRA, PEFT baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fine-tuning LLM (LoRA diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab berikutnya ("Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fine-tuning LLM (LoRA, QLoRA, PEFT meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ke depan, hasilnya diteruskan ke "Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fine-tuning LLM (LoRA — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fine-tuning LLM (LoRA dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada kasus nyata pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fine-tuning LLM (LoRA, QLoRA, PEFT dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — suhu dan top-p mengubah dekoding, bukan pengetahuan. Pembaca dikenalkan pada kosakata pokoknya — fine-tuning LLM (LoRA; QLoRA; PEFT — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fine-tuning LLM (LoRA, QLoRA, PEFT bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fine-tuning LLM (LoRA, QLoRA, PEFT dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT diambil kasus yang memuat fine-tuning LLM (LoRA, lalu fine-tuning LLM (LoRA, QLoRA, PEFT dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fine-tuning LLM (LoRA dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fine-tuning LLM (LoRA, QLoRA, PEFT harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fine-tuning LLM (LoRA, QLoRA, PEFT, kekeliruan khas pembaca adalah tertukar antara fine-tuning LLM (LoRA dan QLoRA, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fine-tuning LLM (LoRA — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fine-tuning LLM (LoRA dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fine-tuning LLM (LoRA, QLoRA, PEFT dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (fine-tuning LLM (LoRA; QLoRA; PEFT) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fine-tuning LLM (LoRA, QLoRA, PEFT bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fine-tuning LLM (LoRA, QLoRA, PEFT dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT diambil kasus yang memuat fine-tuning LLM (LoRA, lalu fine-tuning LLM (LoRA, QLoRA, PEFT dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fine-tuning LLM (LoRA dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fine-tuning LLM (LoRA, QLoRA, PEFT harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fine-tuning LLM (LoRA, QLoRA, PEFT, kekeliruan khas pembaca adalah tertukar antara fine-tuning LLM (LoRA dan QLoRA, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fine-tuning LLM (LoRA dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fine-tuning LLM (LoRA dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fine-tuning LLM (LoRA, QLoRA, PEFT dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — fine-tuning LLM (LoRA; QLoRA; PEFT — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fine-tuning LLM (LoRA, QLoRA, PEFT bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fine-tuning LLM (LoRA, QLoRA, PEFT dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT diambil kasus yang memuat fine-tuning LLM (LoRA, lalu fine-tuning LLM (LoRA, QLoRA, PEFT dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fine-tuning LLM (LoRA dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fine-tuning LLM (LoRA, QLoRA, PEFT harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fine-tuning LLM (LoRA dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fine-tuning LLM (LoRA, QLoRA, PEFT dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (fine-tuning LLM (LoRA; QLoRA; PEFT) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fine-tuning LLM (LoRA, QLoRA, PEFT bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fine-tuning LLM (LoRA, QLoRA, PEFT dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT diambil kasus yang memuat fine-tuning LLM (LoRA, lalu fine-tuning LLM (LoRA, QLoRA, PEFT dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fine-tuning LLM (LoRA dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fine-tuning LLM (LoRA, QLoRA, PEFT harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT untuk dipakai pada bab berikutnya, "Pendalaman: dataset preparation". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fine-tuning LLM (LoRA, QLoRA, PEFT, kekeliruan khas pembaca adalah tertukar antara fine-tuning LLM (LoRA dan QLoRA, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pendalaman: dataset preparation</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian dataset preparation dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar dataset preparation; Penerapan dataset preparation pada kasus nyata; Pertanyaan terbuka terkait dataset preparation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: dataset preparation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian dataset preparation dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian pendalaman: dataset preparation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dataset preparation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian dataset preparation dalam pendalaman: dataset preparation</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dataset preparation dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — dataset preparation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: dataset preparation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dataset preparation bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dataset preparation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: dataset preparation diambil kasus yang memuat dataset preparation, lalu dataset preparation dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dataset preparation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dataset preparation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: dataset preparation. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, dataset preparation meletakkan bekal bagi seluruh rangkaian pendalaman: dataset preparation. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: dataset preparation dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian pendalaman: dataset preparation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dataset preparation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: dataset preparation</li>
    <li>Pokok hubungan dasar dataset preparation pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dataset preparation dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (dataset preparation) diurai lebih dulu, sebab kekeliruan pada pendalaman: dataset preparation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dataset preparation bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dataset preparation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: dataset preparation diambil kasus yang memuat dataset preparation, lalu dataset preparation dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dataset preparation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dataset preparation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: dataset preparation. Ruang subbab sebelumnya ("Pengertian dataset preparation dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan dataset preparation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian dataset preparation dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan dataset preparation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: dataset preparation dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada dataset preparation, kekeliruan khas pembaca adalah tertukar antara dataset preparation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan dataset preparation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian pendalaman: dataset preparation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil dataset preparation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan dataset preparation pada kasus nyata dalam pendalaman: dataset preparation</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dataset preparation, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Pembaca dikenalkan pada kosakata pokoknya — dataset preparation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: dataset preparation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dataset preparation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dataset preparation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: dataset preparation yang memuat dataset preparation: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada dataset preparation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dataset preparation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dataset preparation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: dataset preparation. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar dataset preparation") dan subbab berikutnya ("Pertanyaan terbuka terkait dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar dataset preparation" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada dataset preparation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (halusinasi adalah masalah keandalan sistem, bukan sekadar model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian pendalaman: dataset preparation. Pada akhir subbab, pembaca sanggup membedakan dataset preparation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: dataset preparation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait dataset preparation dalam pendalaman: dataset preparation</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dataset preparation, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — dataset preparation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: dataset preparation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dataset preparation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dataset preparation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: dataset preparation yang memuat dataset preparation: diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada dataset preparation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dataset preparation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dataset preparation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: dataset preparation. Ruang subbab sebelumnya ("Penerapan dataset preparation pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan dataset preparation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian pendalaman: dataset preparation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dataset preparation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan dataset preparation dalam pendalaman: dataset preparation</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dataset preparation dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — dataset preparation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: dataset preparation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dataset preparation bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dataset preparation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: dataset preparation diambil kasus yang memuat dataset preparation, lalu dataset preparation dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dataset preparation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dataset preparation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: dataset preparation. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait dataset preparation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait dataset preparation" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: dataset preparation dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada dataset preparation, kekeliruan khas pembaca adalah tertukar antara dataset preparation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian pendalaman: dataset preparation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dataset preparation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam dataset preparation dalam pendalaman: dataset preparation</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dataset preparation, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Unsur istilah yang menyusunnya (dataset preparation) diurai lebih dulu, sebab kekeliruan pada pendalaman: dataset preparation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dataset preparation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dataset preparation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: dataset preparation yang memuat dataset preparation: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada dataset preparation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dataset preparation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dataset preparation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: dataset preparation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan dataset preparation") dan subbab berikutnya ("Sintesis sementara mengenai dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan dataset preparation" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian pendalaman: dataset preparation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dataset preparation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai dataset preparation dalam pendalaman: dataset preparation</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dataset preparation dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Unsur istilah yang menyusunnya (dataset preparation) diurai lebih dulu, sebab kekeliruan pada pendalaman: dataset preparation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dataset preparation bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dataset preparation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: dataset preparation diambil kasus yang memuat dataset preparation, lalu dataset preparation dikerjakan mengikuti pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dataset preparation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dataset preparation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: dataset preparation. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam dataset preparation" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: dataset preparation untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: dataset preparation dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Penerapan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: bahasa Indonesia dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok hubungan dasar aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Istilah penyusunnya — aplikasi: bahasa Indonesia; domain spesifik: hukum; medis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) yang memuat aplikasi: bahasa Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: bahasa Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab berikutnya ("Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (halusinasi adalah masalah keandalan sistem, bukan sekadar model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: bahasa Indonesia dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: bahasa Indonesia dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: bahasa Indonesia; domain spesifik: hukum; medis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) yang memuat aplikasi: bahasa Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: bahasa Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (embedding kalimat untuk temu kembali berbeda dari embedding token); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pada akhir subbab, pembaca sanggup membedakan aplikasi: bahasa Indonesia dari domain spesifik: hukum dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Unsur istilah yang menyusunnya (aplikasi: bahasa Indonesia; domain spesifik: hukum; medis)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) yang memuat aplikasi: bahasa Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: bahasa Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: bahasa Indonesia — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi: bahasa Indonesia dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Istilah penyusunnya — aplikasi: bahasa Indonesia; domain spesifik: hukum; medis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) yang memuat aplikasi: bahasa Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: bahasa Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (prompt mengubah konteks; pralatih mengubah parameter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: bahasa Indonesia — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok kegagalan model aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Unsur istilah yang menyusunnya (aplikasi: bahasa Indonesia; domain spesifik: hukum; medis)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) yang memuat aplikasi: bahasa Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: bahasa Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Penerapan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: bahasa Indonesia — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: bahasa Indonesia dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: bahasa Indonesia; domain spesifik: hukum; medis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) yang memuat aplikasi: bahasa Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: bahasa Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: bahasa Indonesia dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: bahasa Indonesia dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: bahasa Indonesia; domain spesifik: hukum; medis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: bahasa Indonesia dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: bahasa Indonesia yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: bahasa Indonesia dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: bahasa Indonesia dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — aplikasi: bahasa Indonesia; domain spesifik: hukum; medis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: bahasa Indonesia dari awal sampai akhir: rumusan soal, penerapan pakem embedding kalimat untuk temu kembali berbeda dari embedding token pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: bahasa Indonesia yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: bahasa Indonesia dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok hubungan dasar aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (aplikasi: bahasa Indonesia; domain spesifik: hukum; medis)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) yang memuat aplikasi: bahasa Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: bahasa Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Pengertian aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (suhu dan top-p mengubah dekoding, bukan pengetahuan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pada akhir subbab, pembaca sanggup membedakan aplikasi: bahasa Indonesia dari domain spesifik: hukum dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: bahasa Indonesia dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: bahasa Indonesia; domain spesifik: hukum; medis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) yang memuat aplikasi: bahasa Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: bahasa Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (embedding kalimat untuk temu kembali berbeda dari embedding token); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: bahasa Indonesia dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — aplikasi: bahasa Indonesia; domain spesifik: hukum; medis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: bahasa Indonesia dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: bahasa Indonesia yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pada akhir subbab, pembaca sanggup membedakan aplikasi: bahasa Indonesia dari domain spesifik: hukum dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: bahasa Indonesia dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Unsur istilah yang menyusunnya (aplikasi: bahasa Indonesia; domain spesifik: hukum; medis)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) yang memuat aplikasi: bahasa Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: bahasa Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: bahasa Indonesia dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Istilah penyusunnya — aplikasi: bahasa Indonesia; domain spesifik: hukum; medis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) yang memuat aplikasi: bahasa Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: bahasa Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (prompt mengubah konteks; pralatih mengubah parameter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model fine-tuning LLM (LoRA, QLoRA, PEFT; Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT; Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Pada akhir subbab, pembaca sanggup membedakan fine-tuning LLM (LoRA dari QLoRA dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fine-tuning LLM (LoRA dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fine-tuning LLM (LoRA, QLoRA, PEFT, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — fine-tuning LLM (LoRA; QLoRA; PEFT — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fine-tuning LLM (LoRA, QLoRA, PEFT.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT yang memuat fine-tuning LLM (LoRA: diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada fine-tuning LLM (LoRA, QLoRA, PEFT baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fine-tuning LLM (LoRA diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fine-tuning LLM (LoRA, QLoRA, PEFT meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fine-tuning LLM (LoRA — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok kegagalan model fine-tuning LLM (LoRA pada subbab ini</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fine-tuning LLM (LoRA, QLoRA, PEFT sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Unsur istilah yang menyusunnya (fine-tuning LLM (LoRA; QLoRA; PEFT) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fine-tuning LLM (LoRA, QLoRA, PEFT diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fine-tuning LLM (LoRA, QLoRA, PEFT pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fine-tuning LLM (LoRA dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada fine-tuning LLM (LoRA, QLoRA, PEFT, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fine-tuning LLM (LoRA yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fine-tuning LLM (LoRA, QLoRA, PEFT dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fine-tuning LLM (LoRA, QLoRA, PEFT sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fine-tuning LLM (LoRA dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fine-tuning LLM (LoRA dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fine-tuning LLM (LoRA, QLoRA, PEFT, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Istilah penyusunnya — fine-tuning LLM (LoRA; QLoRA; PEFT — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fine-tuning LLM (LoRA, QLoRA, PEFT.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT yang memuat fine-tuning LLM (LoRA: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada fine-tuning LLM (LoRA, QLoRA, PEFT baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fine-tuning LLM (LoRA diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model fine-tuning LLM (LoRA, QLoRA, PEFT" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Pada akhir subbab, pembaca sanggup membedakan fine-tuning LLM (LoRA dari QLoRA dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fine-tuning LLM (LoRA, QLoRA, PEFT, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — fine-tuning LLM (LoRA; QLoRA; PEFT — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fine-tuning LLM (LoRA, QLoRA, PEFT.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT yang memuat fine-tuning LLM (LoRA: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada fine-tuning LLM (LoRA, QLoRA, PEFT baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fine-tuning LLM (LoRA diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Sintesis sementara mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fine-tuning LLM (LoRA, QLoRA, PEFT ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (prompt mengubah konteks; pralatih mengubah parameter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Pada akhir subbab, pembaca sanggup membedakan fine-tuning LLM (LoRA dari QLoRA dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fine-tuning LLM (LoRA dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fine-tuning LLM (LoRA, QLoRA, PEFT dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — fine-tuning LLM (LoRA; QLoRA; PEFT — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fine-tuning LLM (LoRA, QLoRA, PEFT bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fine-tuning LLM (LoRA, QLoRA, PEFT dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT diambil kasus yang memuat fine-tuning LLM (LoRA, lalu fine-tuning LLM (LoRA, QLoRA, PEFT dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fine-tuning LLM (LoRA dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fine-tuning LLM (LoRA, QLoRA, PEFT harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pada akhir subbab, pembaca sanggup membedakan aplikasi: bahasa Indonesia dari domain spesifik: hukum dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok hubungan dasar aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: bahasa Indonesia; domain spesifik: hukum; medis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) diambil kasus yang memuat aplikasi: bahasa Indonesia, lalu aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: bahasa Indonesia dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab berikutnya ("Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), kekeliruan khas pembaca adalah tertukar antara aplikasi: bahasa Indonesia dan domain spesifik: hukum, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pada akhir subbab, pembaca sanggup membedakan aplikasi: bahasa Indonesia dari domain spesifik: hukum dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: bahasa Indonesia dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi: bahasa Indonesia; domain spesifik: hukum; medis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: bahasa Indonesia dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: bahasa Indonesia yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: bahasa Indonesia tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok kegagalan model aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi: bahasa Indonesia; domain spesifik: hukum; medis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) diambil kasus yang memuat aplikasi: bahasa Indonesia, lalu aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: bahasa Indonesia dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pada akhir subbab, pembaca sanggup membedakan aplikasi: bahasa Indonesia dari domain spesifik: hukum dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi: bahasa Indonesia; domain spesifik: hukum; medis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) diambil kasus yang memuat aplikasi: bahasa Indonesia, lalu aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: bahasa Indonesia dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), kekeliruan khas pembaca adalah tertukar antara aplikasi: bahasa Indonesia dan domain spesifik: hukum, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: bahasa Indonesia dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: bahasa Indonesia dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (aplikasi: bahasa Indonesia; domain spesifik: hukum; medis)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) yang memuat aplikasi: bahasa Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: bahasa Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi di industri". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Model teoretis untuk aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di industri; Bukti, data, dan contoh pendukung aplikasi di industri; Salah tafsir yang lazim mengenai aplikasi di industri; Pertanyaan terbuka terkait aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian model teoretis untuk aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk aplikasi di industri</li>
    <li>Pokok hubungan dasar aplikasi di industri pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di industri. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi di industri. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (suhu dan top-p mengubah dekoding, bukan pengetahuan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian model teoretis untuk aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk aplikasi di industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di industri. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian model teoretis untuk aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri dalam model teoretis untuk aplikasi di industri</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di industri. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (prompt mengubah konteks; pralatih mengubah parameter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian model teoretis untuk aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri dalam model teoretis untuk aplikasi di industri</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di industri. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian model teoretis untuk aplikasi di industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri dalam model teoretis untuk aplikasi di industri</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di industri. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi di industri untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada dataset preparation". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di industri dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Parameter penentu dan sensitivitasnya pada dataset preparation</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar dataset preparation; Bukti, data, dan contoh pendukung dataset preparation; Penerapan dataset preparation pada kasus nyata; Pertanyaan terbuka terkait dataset preparation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada dataset preparation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada dataset preparation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dataset preparation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada dataset preparation</li>
    <li>Pokok hubungan dasar dataset preparation pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dataset preparation, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Pembaca dikenalkan pada kosakata pokoknya — dataset preparation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada dataset preparation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dataset preparation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dataset preparation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada dataset preparation yang memuat dataset preparation: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada dataset preparation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dataset preparation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dataset preparation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada dataset preparation dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, dataset preparation meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada dataset preparation. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada dataset preparation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (prompt mengubah konteks; pralatih mengubah parameter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada dataset preparation. Pada akhir subbab, pembaca sanggup membedakan dataset preparation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada dataset preparation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada dataset preparation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung dataset preparation pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dataset preparation sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — dataset preparation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada dataset preparation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dataset preparation diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dataset preparation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dataset preparation dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada dataset preparation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dataset preparation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dataset preparation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada dataset preparation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar dataset preparation") dan subbab berikutnya ("Penerapan dataset preparation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar dataset preparation" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan dataset preparation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dataset preparation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan dataset preparation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada dataset preparation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil dataset preparation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan dataset preparation pada kasus nyata dalam parameter penentu dan sensitivitasnya pada dataset preparation</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dataset preparation sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — dataset preparation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada dataset preparation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dataset preparation diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dataset preparation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dataset preparation dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada dataset preparation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dataset preparation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dataset preparation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada dataset preparation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung dataset preparation") dan subbab berikutnya ("Pertanyaan terbuka terkait dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung dataset preparation" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dataset preparation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada dataset preparation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada dataset preparation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada dataset preparation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dataset preparation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait dataset preparation dalam parameter penentu dan sensitivitasnya pada dataset preparation</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dataset preparation sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — dataset preparation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada dataset preparation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dataset preparation diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dataset preparation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dataset preparation dari awal sampai akhir: rumusan soal, penerapan pakem embedding kalimat untuk temu kembali berbeda dari embedding token pada dataset preparation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dataset preparation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dataset preparation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada dataset preparation. Ruang subbab sebelumnya ("Penerapan dataset preparation pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan dataset preparation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dataset preparation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada dataset preparation. Pada akhir subbab, pembaca sanggup membedakan dataset preparation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada dataset preparation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang dataset preparation dalam parameter penentu dan sensitivitasnya pada dataset preparation</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dataset preparation dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Unsur istilah yang menyusunnya (dataset preparation) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada dataset preparation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dataset preparation bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dataset preparation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada dataset preparation diambil kasus yang memuat dataset preparation, lalu dataset preparation dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dataset preparation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dataset preparation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada dataset preparation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait dataset preparation" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada dataset preparation untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada dataset preparation dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: bahasa Indonesia tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok hubungan dasar aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Unsur istilah yang menyusunnya (aplikasi: bahasa Indonesia; domain spesifik: hukum; medis)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: bahasa Indonesia, domain spesifik: hukum, medis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) yang memuat aplikasi: bahasa Indonesia: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: bahasa Indonesia diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (50 token virtual menambah hanya 0,2 juta parameter Mistral-7B); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: bahasa Indonesia dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok kegagalan model aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — aplikasi: bahasa Indonesia; domain spesifik: hukum; medis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) diambil kasus yang memuat aplikasi: bahasa Indonesia, lalu aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: bahasa Indonesia dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: bahasa Indonesia dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (aplikasi: bahasa Indonesia; domain spesifik: hukum; medis)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) diringkas oleh pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: bahasa Indonesia dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: bahasa Indonesia yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: bahasa Indonesia — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (aplikasi: bahasa Indonesia; domain spesifik: hukum; medis)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) diambil kasus yang memuat aplikasi: bahasa Indonesia, lalu aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: bahasa Indonesia dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), kekeliruan khas pembaca adalah tertukar antara aplikasi: bahasa Indonesia dan domain spesifik: hukum, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: bahasa Indonesia — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: bahasa Indonesia dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: bahasa Indonesia; domain spesifik: hukum; medis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: bahasa Indonesia dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: bahasa Indonesia yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)" sebagai bekal masuk; tanpa bekal itu, aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini; Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata; Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT; Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fine-tuning LLM (LoRA dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fine-tuning LLM (LoRA dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fine-tuning LLM (LoRA, QLoRA, PEFT, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Istilah penyusunnya — fine-tuning LLM (LoRA; QLoRA; PEFT — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fine-tuning LLM (LoRA, QLoRA, PEFT.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT yang memuat fine-tuning LLM (LoRA: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada fine-tuning LLM (LoRA, QLoRA, PEFT baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fine-tuning LLM (LoRA diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fine-tuning LLM (LoRA, QLoRA, PEFT meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT. Ke depan, hasilnya diteruskan ke "Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fine-tuning LLM (LoRA — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fine-tuning LLM (LoRA dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada kasus nyata pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fine-tuning LLM (LoRA, QLoRA, PEFT dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — fine-tuning LLM (LoRA; QLoRA; PEFT — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fine-tuning LLM (LoRA, QLoRA, PEFT bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fine-tuning LLM (LoRA, QLoRA, PEFT dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT diambil kasus yang memuat fine-tuning LLM (LoRA, lalu fine-tuning LLM (LoRA, QLoRA, PEFT dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fine-tuning LLM (LoRA dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fine-tuning LLM (LoRA, QLoRA, PEFT harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fine-tuning LLM (LoRA, QLoRA, PEFT, kekeliruan khas pembaca adalah tertukar antara fine-tuning LLM (LoRA dan QLoRA, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fine-tuning LLM (LoRA dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fine-tuning LLM (LoRA dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fine-tuning LLM (LoRA, QLoRA, PEFT sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Istilah penyusunnya — fine-tuning LLM (LoRA; QLoRA; PEFT — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fine-tuning LLM (LoRA, QLoRA, PEFT diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fine-tuning LLM (LoRA, QLoRA, PEFT pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fine-tuning LLM (LoRA dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada fine-tuning LLM (LoRA, QLoRA, PEFT, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fine-tuning LLM (LoRA yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fine-tuning LLM (LoRA, QLoRA, PEFT dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fine-tuning LLM (LoRA, QLoRA, PEFT sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fine-tuning LLM (LoRA — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fine-tuning LLM (LoRA, QLoRA, PEFT, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Unsur istilah yang menyusunnya (fine-tuning LLM (LoRA; QLoRA; PEFT) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fine-tuning LLM (LoRA, QLoRA, PEFT.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT yang memuat fine-tuning LLM (LoRA: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada fine-tuning LLM (LoRA, QLoRA, PEFT baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fine-tuning LLM (LoRA diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fine-tuning LLM (LoRA, QLoRA, PEFT ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (halusinasi adalah masalah keandalan sistem, bukan sekadar model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT. Pada akhir subbab, pembaca sanggup membedakan fine-tuning LLM (LoRA dari QLoRA dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fine-tuning LLM (LoRA, QLoRA, PEFT dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Istilah penyusunnya — fine-tuning LLM (LoRA; QLoRA; PEFT — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fine-tuning LLM (LoRA, QLoRA, PEFT bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fine-tuning LLM (LoRA, QLoRA, PEFT dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT diambil kasus yang memuat fine-tuning LLM (LoRA, lalu fine-tuning LLM (LoRA, QLoRA, PEFT dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fine-tuning LLM (LoRA dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fine-tuning LLM (LoRA, QLoRA, PEFT harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Sintesis sementara mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fine-tuning LLM (LoRA tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fine-tuning LLM (LoRA dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fine-tuning LLM (LoRA, QLoRA, PEFT, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Unsur istilah yang menyusunnya (fine-tuning LLM (LoRA; QLoRA; PEFT) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fine-tuning LLM (LoRA, QLoRA, PEFT.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT yang memuat fine-tuning LLM (LoRA: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada fine-tuning LLM (LoRA, QLoRA, PEFT baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fine-tuning LLM (LoRA diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT untuk dipakai pada bab berikutnya, "Fine-tuning LLM (LoRA, QLoRA, PEFT". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Fine-tuning LLM (LoRA, QLoRA, PEFT</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar fine-tuning LLM (LoRA, QLoRA, PEFT; Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT; Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan fine-tuning LLM (LoRA, QLoRA, PEFT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian fine-tuning LLM (LoRA, QLoRA, PEFT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fine-tuning LLM (LoRA — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fine-tuning LLM (LoRA dalam fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fine-tuning LLM (LoRA, QLoRA, PEFT, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — fine-tuning LLM (LoRA; QLoRA; PEFT — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fine-tuning LLM (LoRA, QLoRA, PEFT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fine-tuning LLM (LoRA, QLoRA, PEFT.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fine-tuning LLM (LoRA, QLoRA, PEFT yang memuat fine-tuning LLM (LoRA: diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada fine-tuning LLM (LoRA, QLoRA, PEFT baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fine-tuning LLM (LoRA diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fine-tuning LLM (LoRA, QLoRA, PEFT meletakkan bekal bagi seluruh rangkaian fine-tuning LLM (LoRA, QLoRA, PEFT. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian fine-tuning LLM (LoRA, QLoRA, PEFT. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fine-tuning LLM (LoRA tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok hubungan dasar fine-tuning LLM (LoRA pada subbab ini</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fine-tuning LLM (LoRA, QLoRA, PEFT sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (fine-tuning LLM (LoRA; QLoRA; PEFT) diurai lebih dulu, sebab kekeliruan pada fine-tuning LLM (LoRA, QLoRA, PEFT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fine-tuning LLM (LoRA, QLoRA, PEFT diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fine-tuning LLM (LoRA, QLoRA, PEFT pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fine-tuning LLM (LoRA dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada fine-tuning LLM (LoRA, QLoRA, PEFT, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fine-tuning LLM (LoRA yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fine-tuning LLM (LoRA, QLoRA, PEFT dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fine-tuning LLM (LoRA, QLoRA, PEFT sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fine-tuning LLM (LoRA, QLoRA, PEFT rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam fine-tuning LLM (LoRA, QLoRA, PEFT. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian fine-tuning LLM (LoRA, QLoRA, PEFT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fine-tuning LLM (LoRA — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fine-tuning LLM (LoRA dalam fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fine-tuning LLM (LoRA, QLoRA, PEFT sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — fine-tuning LLM (LoRA; QLoRA; PEFT — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fine-tuning LLM (LoRA, QLoRA, PEFT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fine-tuning LLM (LoRA, QLoRA, PEFT diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fine-tuning LLM (LoRA, QLoRA, PEFT pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fine-tuning LLM (LoRA dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada fine-tuning LLM (LoRA, QLoRA, PEFT, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fine-tuning LLM (LoRA yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fine-tuning LLM (LoRA, QLoRA, PEFT dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar fine-tuning LLM (LoRA, QLoRA, PEFT" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fine-tuning LLM (LoRA, QLoRA, PEFT sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fine-tuning LLM (LoRA, QLoRA, PEFT rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam fine-tuning LLM (LoRA, QLoRA, PEFT. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian fine-tuning LLM (LoRA, QLoRA, PEFT. Pada akhir subbab, pembaca sanggup membedakan fine-tuning LLM (LoRA dari QLoRA dan memilih pendekatan yang tepat untuk masing-masing di dalam fine-tuning LLM (LoRA, QLoRA, PEFT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fine-tuning LLM (LoRA dalam fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fine-tuning LLM (LoRA, QLoRA, PEFT dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — suhu dan top-p mengubah dekoding, bukan pengetahuan. Pembaca dikenalkan pada kosakata pokoknya — fine-tuning LLM (LoRA; QLoRA; PEFT — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fine-tuning LLM (LoRA, QLoRA, PEFT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fine-tuning LLM (LoRA, QLoRA, PEFT bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fine-tuning LLM (LoRA, QLoRA, PEFT dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fine-tuning LLM (LoRA, QLoRA, PEFT diambil kasus yang memuat fine-tuning LLM (LoRA, lalu fine-tuning LLM (LoRA, QLoRA, PEFT dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fine-tuning LLM (LoRA dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fine-tuning LLM (LoRA, QLoRA, PEFT harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan fine-tuning LLM (LoRA, QLoRA, PEFT dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian fine-tuning LLM (LoRA, QLoRA, PEFT. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fine-tuning LLM (LoRA tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fine-tuning LLM (LoRA dalam fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fine-tuning LLM (LoRA, QLoRA, PEFT dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — fine-tuning LLM (LoRA; QLoRA; PEFT — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fine-tuning LLM (LoRA, QLoRA, PEFT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fine-tuning LLM (LoRA, QLoRA, PEFT bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fine-tuning LLM (LoRA, QLoRA, PEFT dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fine-tuning LLM (LoRA, QLoRA, PEFT diambil kasus yang memuat fine-tuning LLM (LoRA, lalu fine-tuning LLM (LoRA, QLoRA, PEFT dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fine-tuning LLM (LoRA dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fine-tuning LLM (LoRA, QLoRA, PEFT harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan fine-tuning LLM (LoRA, QLoRA, PEFT dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fine-tuning LLM (LoRA, QLoRA, PEFT secara tepat dalam rangkaian fine-tuning LLM (LoRA, QLoRA, PEFT. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fine-tuning LLM (LoRA tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA dalam fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fine-tuning LLM (LoRA, QLoRA, PEFT, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — fine-tuning LLM (LoRA; QLoRA; PEFT — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fine-tuning LLM (LoRA, QLoRA, PEFT. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fine-tuning LLM (LoRA, QLoRA, PEFT.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fine-tuning LLM (LoRA, QLoRA, PEFT yang memuat fine-tuning LLM (LoRA: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada fine-tuning LLM (LoRA, QLoRA, PEFT baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fine-tuning LLM (LoRA diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fine-tuning LLM (LoRA, QLoRA, PEFT, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT" sebagai bekal masuk; tanpa bekal itu, fine-tuning LLM (LoRA, QLoRA, PEFT kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal fine-tuning LLM (LoRA, QLoRA, PEFT untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang dataset preparation". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Batas keabsahan uraian tentang dataset preparation</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar dataset preparation; Batas keabsahan dan kegagalan model dataset preparation; Pertanyaan terbuka terkait dataset preparation; Sejarah singkat pemahaman tentang dataset preparation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang dataset preparation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian batas keabsahan uraian tentang dataset preparation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil dataset preparation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang dataset preparation</li>
    <li>Pokok hubungan dasar dataset preparation pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dataset preparation, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Unsur istilah yang menyusunnya (dataset preparation) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang dataset preparation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dataset preparation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dataset preparation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang dataset preparation yang memuat dataset preparation: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada dataset preparation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dataset preparation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dataset preparation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang dataset preparation. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, dataset preparation meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang dataset preparation. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada dataset preparation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (prompt mengubah konteks; pralatih mengubah parameter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian batas keabsahan uraian tentang dataset preparation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil dataset preparation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang dataset preparation</li>
    <li>Pokok kegagalan model dataset preparation pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dataset preparation dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — dataset preparation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang dataset preparation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dataset preparation bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dataset preparation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang dataset preparation diambil kasus yang memuat dataset preparation, lalu dataset preparation dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dataset preparation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dataset preparation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang dataset preparation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar dataset preparation") dan subbab berikutnya ("Pertanyaan terbuka terkait dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar dataset preparation" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang dataset preparation dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian batas keabsahan uraian tentang dataset preparation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dataset preparation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait dataset preparation dalam batas keabsahan uraian tentang dataset preparation</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dataset preparation sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (dataset preparation) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang dataset preparation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dataset preparation diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dataset preparation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dataset preparation dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada dataset preparation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dataset preparation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dataset preparation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang dataset preparation. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model dataset preparation") dan subbab berikutnya ("Sejarah singkat pemahaman tentang dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model dataset preparation" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dataset preparation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian batas keabsahan uraian tentang dataset preparation. Pada akhir subbab, pembaca sanggup membedakan dataset preparation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang dataset preparation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang dataset preparation dalam batas keabsahan uraian tentang dataset preparation</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dataset preparation, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (dataset preparation) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang dataset preparation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dataset preparation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dataset preparation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang dataset preparation yang memuat dataset preparation: diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada dataset preparation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dataset preparation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dataset preparation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang dataset preparation. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait dataset preparation") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait dataset preparation" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan dataset preparation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dataset preparation secara tepat dalam rangkaian batas keabsahan uraian tentang dataset preparation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil dataset preparation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan dataset preparation dalam batas keabsahan uraian tentang dataset preparation</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dataset preparation sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Pembaca dikenalkan pada kosakata pokoknya — dataset preparation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang dataset preparation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dataset preparation diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dataset preparation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dataset preparation dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada dataset preparation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dataset preparation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dataset preparation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang dataset preparation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang dataset preparation" sebagai bekal masuk; tanpa bekal itu, dataset preparation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang dataset preparation untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aplikasi di industri". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dataset preparation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada dataset preparation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang dataset preparation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem prompt mengubah konteks; pralatih mengubah parameter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Parameter penentu dan sensitivitasnya pada aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi di industri; Penerapan aplikasi di industri pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di industri; Sejarah singkat pemahaman tentang aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada aplikasi di industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem embedding kalimat untuk temu kembali berbeda dari embedding token pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di industri. Ruang subbab berikutnya ("Penerapan aplikasi di industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi di industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri pada kasus nyata dalam parameter penentu dan sensitivitasnya pada aplikasi di industri</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di industri. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem prompt mengubah konteks; pralatih mengubah parameter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri dalam parameter penentu dan sensitivitasnya pada aplikasi di industri</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi di industri pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi di industri dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri dalam parameter penentu dan sensitivitasnya pada aplikasi di industri</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri dalam parameter penentu dan sensitivitasnya pada aplikasi di industri</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi di industri dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri dalam parameter penentu dan sensitivitasnya pada aplikasi di industri</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri dalam parameter penentu dan sensitivitasnya pada aplikasi di industri</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di industri. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aplikasi di industri untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (halusinasi adalah masalah keandalan sistem, bukan sekadar model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (halusinasi adalah masalah keandalan sistem, bukan sekadar model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (suhu dan top-p mengubah dekoding, bukan pengetahuan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Model Bahasa Besar dan AI Generatif. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
