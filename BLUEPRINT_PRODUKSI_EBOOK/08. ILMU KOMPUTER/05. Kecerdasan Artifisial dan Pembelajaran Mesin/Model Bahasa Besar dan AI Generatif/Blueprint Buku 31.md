<h1>Prompt Engineering: Zero-Shot hingga CoT</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> Prompt engineering (zero-shot, few-shot, chain-of-thought, tree-of-thought, ReAct; aplikasi: alur kerja AI, agent); aplikasi di industri (AI productivity). TIDAK membahas LLM dasar (dibahas di Buku 33)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT. Ruang subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Di sini peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pralatih mempelajari prediksi token berikutnya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar aplikasi di industri (AI productivity)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: prompt Engineering: Zero-Shot hingga CoT dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pertanyaan terbuka seputar aplikasi di industri (AI productivity)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian aplikasi di industri (AI productivity) dan kedudukannya dalam bab ini; Penerapan aplikasi di industri (AI productivity) pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity); Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi di industri (AI productivity) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri (AI productivity) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi di industri (AI productivity). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (AI productivity) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri (AI productivity) dalam pertanyaan terbuka seputar aplikasi di industri (AI productivity)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (AI productivity) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (aplikasi di industri (AI productivity)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi di industri (AI productivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (AI productivity) diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (AI productivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (AI productivity) dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada aplikasi di industri (AI productivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (AI productivity) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (AI productivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi di industri (AI productivity). Ruang subbab berikutnya ("Penerapan aplikasi di industri (AI productivity) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (AI productivity) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar aplikasi di industri (AI productivity). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri (AI productivity) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (AI productivity) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi di industri (AI productivity) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi di industri (AI productivity). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (AI productivity) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi di industri (AI productivity).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri (AI productivity) pada kasus nyata dalam pertanyaan terbuka seputar aplikasi di industri (AI productivity)</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (AI productivity), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi di industri (AI productivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (AI productivity).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (AI productivity), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi di industri (AI productivity) yang memuat aplikasi di industri (AI productivity): diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada aplikasi di industri (AI productivity) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (AI productivity) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (AI productivity), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi di industri (AI productivity) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi di industri (AI productivity) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri (AI productivity) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri (AI productivity) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pralatih mempelajari prediksi token berikutnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi di industri (AI productivity). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (AI productivity) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri (AI productivity) dalam pertanyaan terbuka seputar aplikasi di industri (AI productivity)</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (AI productivity) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Unsur istilah yang menyusunnya (aplikasi di industri (AI productivity)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi di industri (AI productivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (AI productivity) diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (AI productivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (AI productivity) dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada aplikasi di industri (AI productivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (AI productivity) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (AI productivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Penerapan aplikasi di industri (AI productivity) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri (AI productivity) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (AI productivity) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (AI productivity) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar aplikasi di industri (AI productivity). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi di industri (AI productivity). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (AI productivity) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri (AI productivity) dalam pertanyaan terbuka seputar aplikasi di industri (AI productivity)</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (AI productivity) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi di industri (AI productivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (AI productivity) bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (AI productivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi di industri (AI productivity) diambil kasus yang memuat aplikasi di industri (AI productivity), lalu aplikasi di industri (AI productivity) dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (AI productivity) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (AI productivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi di industri (AI productivity) dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi di industri (AI productivity). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (AI productivity) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi di industri (AI productivity).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity) dalam pertanyaan terbuka seputar aplikasi di industri (AI productivity)</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (AI productivity), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi di industri (AI productivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (AI productivity).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (AI productivity), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi di industri (AI productivity) yang memuat aplikasi di industri (AI productivity): diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada aplikasi di industri (AI productivity) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (AI productivity) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (AI productivity), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar aplikasi di industri (AI productivity) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan aplikasi di industri (AI productivity)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri (AI productivity) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pralatih mempelajari prediksi token berikutnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Contoh penerapan gagasan aplikasi di industri (AI productivity)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian aplikasi di industri (AI productivity) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di industri (AI productivity); Mekanisme aplikasi di industri (AI productivity) langkah demi langkah; Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aplikasi di industri (AI productivity) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri (AI productivity) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di industri (AI productivity). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (AI productivity) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri (AI productivity) dalam contoh penerapan gagasan aplikasi di industri (AI productivity)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (AI productivity) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (AI productivity) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi di industri (AI productivity), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (AI productivity) bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (AI productivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi di industri (AI productivity) diambil kasus yang memuat aplikasi di industri (AI productivity), lalu aplikasi di industri (AI productivity) dikerjakan mengikuti pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (AI productivity) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (AI productivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi di industri (AI productivity). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (AI productivity) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan aplikasi di industri (AI productivity). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi di industri (AI productivity) dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di industri (AI productivity). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (AI productivity) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan aplikasi di industri (AI productivity)</li>
    <li>Pokok hubungan dasar aplikasi di industri (AI productivity) pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (AI productivity) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi di industri (AI productivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (AI productivity) diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (AI productivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (AI productivity) dari awal sampai akhir: rumusan soal, penerapan pakem embedding kalimat untuk temu kembali berbeda dari embedding token pada aplikasi di industri (AI productivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (AI productivity) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (AI productivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi di industri (AI productivity) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi di industri (AI productivity) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi di industri (AI productivity) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri (AI productivity) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di industri (AI productivity) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (AI productivity) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (AI productivity) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan aplikasi di industri (AI productivity). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem prompt mengubah konteks; pralatih mengubah parameter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi di industri (AI productivity) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di industri (AI productivity). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (AI productivity) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri (AI productivity) langkah demi langkah dalam contoh penerapan gagasan aplikasi di industri (AI productivity)</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (AI productivity) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Unsur istilah yang menyusunnya (aplikasi di industri (AI productivity)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi di industri (AI productivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (AI productivity) diringkas oleh pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (AI productivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (AI productivity) dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada aplikasi di industri (AI productivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (AI productivity) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (AI productivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri (AI productivity)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (AI productivity) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (AI productivity) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan aplikasi di industri (AI productivity). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di industri (AI productivity). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (AI productivity) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri (AI productivity) dalam contoh penerapan gagasan aplikasi di industri (AI productivity)</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (AI productivity) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi di industri (AI productivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (AI productivity) diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (AI productivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (AI productivity) dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada aplikasi di industri (AI productivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (AI productivity) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (AI productivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Mekanisme aplikasi di industri (AI productivity) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di industri (AI productivity) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (AI productivity) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (AI productivity) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan aplikasi di industri (AI productivity). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem embedding kalimat untuk temu kembali berbeda dari embedding token, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di industri (AI productivity). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (AI productivity) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri (AI productivity) dalam contoh penerapan gagasan aplikasi di industri (AI productivity)</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (AI productivity) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (aplikasi di industri (AI productivity)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi di industri (AI productivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (AI productivity) diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (AI productivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (AI productivity) dari awal sampai akhir: rumusan soal, penerapan pakem embedding kalimat untuk temu kembali berbeda dari embedding token pada aplikasi di industri (AI productivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (AI productivity) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (AI productivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (AI productivity) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di industri (AI productivity). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (AI productivity) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity) dalam contoh penerapan gagasan aplikasi di industri (AI productivity)</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (AI productivity) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (AI productivity) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi di industri (AI productivity), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (AI productivity) bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (AI productivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi di industri (AI productivity) diambil kasus yang memuat aplikasi di industri (AI productivity), lalu aplikasi di industri (AI productivity) dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (AI productivity) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (AI productivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri (AI productivity)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi di industri (AI productivity) dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri (AI productivity), kekeliruan khas pembaca adalah tertukar antara aplikasi di industri (AI productivity) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di industri (AI productivity). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (AI productivity) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi di industri (AI productivity).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri (AI productivity) dalam contoh penerapan gagasan aplikasi di industri (AI productivity)</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (AI productivity), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi di industri (AI productivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (AI productivity).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (AI productivity), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi di industri (AI productivity) yang memuat aplikasi di industri (AI productivity): diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada aplikasi di industri (AI productivity) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (AI productivity) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (AI productivity), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi di industri (AI productivity) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan aplikasi di industri (AI productivity) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar aplikasi: alur kerja AI, agent)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pertanyaan terbuka seputar aplikasi: alur kerja AI, agent)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent); Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi: alur kerja AI, agent) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Pada akhir subbab, pembaca sanggup membedakan aplikasi: alur kerja AI dari agent) dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: alur kerja AI dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: alur kerja AI, agent) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — aplikasi: alur kerja AI; agent) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: alur kerja AI, agent) diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: alur kerja AI, agent) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: alur kerja AI dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada aplikasi: alur kerja AI, agent), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: alur kerja AI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: alur kerja AI, agent) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: alur kerja AI, agent) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: alur kerja AI, agent) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Pada akhir subbab, pembaca sanggup membedakan aplikasi: alur kerja AI dari agent) dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent)</li>
    <li>Pokok hubungan dasar aplikasi: alur kerja AI pada subbab ini</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (aplikasi: alur kerja AI; agent)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi: alur kerja AI, agent) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi: alur kerja AI, agent) dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: alur kerja AI, agent), kekeliruan khas pembaca adalah tertukar antara aplikasi: alur kerja AI dan agent), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Pada akhir subbab, pembaca sanggup membedakan aplikasi: alur kerja AI dari agent) dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: alur kerja AI dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: alur kerja AI, agent), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: alur kerja AI, agent).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: alur kerja AI, agent), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi: alur kerja AI, agent) yang memuat aplikasi: alur kerja AI: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada aplikasi: alur kerja AI, agent) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: alur kerja AI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: alur kerja AI, agent), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: alur kerja AI, agent) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (embedding kalimat untuk temu kembali berbeda dari embedding token); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Pada akhir subbab, pembaca sanggup membedakan aplikasi: alur kerja AI dari agent) dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi: alur kerja AI pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: alur kerja AI, agent) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (aplikasi: alur kerja AI; agent)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi: alur kerja AI, agent) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: alur kerja AI, agent) diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: alur kerja AI, agent) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: alur kerja AI dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada aplikasi: alur kerja AI, agent), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: alur kerja AI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: alur kerja AI, agent) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi: alur kerja AI, agent) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: alur kerja AI, agent) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Pada akhir subbab, pembaca sanggup membedakan aplikasi: alur kerja AI dari agent) dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent)</li>
    <li>Pokok kegagalan model aplikasi: alur kerja AI pada subbab ini</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: alur kerja AI, agent) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — aplikasi: alur kerja AI; agent) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: alur kerja AI, agent) diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: alur kerja AI, agent) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: alur kerja AI dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada aplikasi: alur kerja AI, agent), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: alur kerja AI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: alur kerja AI, agent) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: alur kerja AI, agent) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: alur kerja AI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: alur kerja AI dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — aplikasi: alur kerja AI; agent) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi: alur kerja AI, agent) dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: alur kerja AI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: alur kerja AI dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar aplikasi: alur kerja AI, agent) untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi: alur kerja AI, agent)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi: alur kerja AI, agent) dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Model teoretis untuk aplikasi: alur kerja AI, agent)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent); Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent); Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi: alur kerja AI, agent) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian model teoretis untuk aplikasi: alur kerja AI, agent). Pada akhir subbab, pembaca sanggup membedakan aplikasi: alur kerja AI dari agent) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi: alur kerja AI, agent).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk aplikasi: alur kerja AI, agent)</li>
    <li>Pokok hubungan dasar aplikasi: alur kerja AI pada subbab ini</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: alur kerja AI, agent). Ruang subbab berikutnya ("Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: alur kerja AI, agent) meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi: alur kerja AI, agent). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: alur kerja AI, agent) dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: alur kerja AI, agent), kekeliruan khas pembaca adalah tertukar antara aplikasi: alur kerja AI dan agent), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian model teoretis untuk aplikasi: alur kerja AI, agent). Pada akhir subbab, pembaca sanggup membedakan aplikasi: alur kerja AI dari agent) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi: alur kerja AI, agent).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: alur kerja AI dalam model teoretis untuk aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: alur kerja AI, agent) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi: alur kerja AI; agent) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi: alur kerja AI, agent). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: alur kerja AI, agent) diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: alur kerja AI, agent) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: alur kerja AI dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada aplikasi: alur kerja AI, agent), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: alur kerja AI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: alur kerja AI, agent) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi: alur kerja AI, agent) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: alur kerja AI, agent) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: alur kerja AI, agent) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi: alur kerja AI, agent). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem prompt mengubah konteks; pralatih mengubah parameter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian model teoretis untuk aplikasi: alur kerja AI, agent). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: alur kerja AI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk aplikasi: alur kerja AI, agent)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi: alur kerja AI pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: alur kerja AI, agent) dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian model teoretis untuk aplikasi: alur kerja AI, agent). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: alur kerja AI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: alur kerja AI dalam model teoretis untuk aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi: alur kerja AI; agent) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi: alur kerja AI, agent). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: alur kerja AI, agent) dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: alur kerja AI, agent), kekeliruan khas pembaca adalah tertukar antara aplikasi: alur kerja AI dan agent), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian model teoretis untuk aplikasi: alur kerja AI, agent). Pada akhir subbab, pembaca sanggup membedakan aplikasi: alur kerja AI dari agent) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi: alur kerja AI, agent).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: alur kerja AI dalam model teoretis untuk aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (aplikasi: alur kerja AI; agent)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi: alur kerja AI, agent) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: alur kerja AI, agent) dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian model teoretis untuk aplikasi: alur kerja AI, agent). Pada akhir subbab, pembaca sanggup membedakan aplikasi: alur kerja AI dari agent) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi: alur kerja AI, agent).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: alur kerja AI dalam model teoretis untuk aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: alur kerja AI, agent) dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian model teoretis untuk aplikasi: alur kerja AI, agent). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: alur kerja AI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI dalam model teoretis untuk aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi: alur kerja AI, agent) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi: alur kerja AI, agent) untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi di industri (AI productivity)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: alur kerja AI, agent) dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Model teoretis untuk aplikasi di industri (AI productivity)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian aplikasi di industri (AI productivity) dan kedudukannya dalam bab ini; Mekanisme aplikasi di industri (AI productivity) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi di industri (AI productivity); Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi di industri (AI productivity) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri (AI productivity) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (AI productivity). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (AI productivity) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri (AI productivity) dalam model teoretis untuk aplikasi di industri (AI productivity)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (AI productivity), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi di industri (AI productivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (AI productivity).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (AI productivity), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di industri (AI productivity) yang memuat aplikasi di industri (AI productivity): diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada aplikasi di industri (AI productivity) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (AI productivity) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (AI productivity), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (AI productivity) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi di industri (AI productivity) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (AI productivity) meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi di industri (AI productivity). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di industri (AI productivity) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di industri (AI productivity) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (AI productivity). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (AI productivity) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri (AI productivity) langkah demi langkah dalam model teoretis untuk aplikasi di industri (AI productivity)</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (AI productivity) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (aplikasi di industri (AI productivity)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di industri (AI productivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (AI productivity) bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (AI productivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di industri (AI productivity) diambil kasus yang memuat aplikasi di industri (AI productivity), lalu aplikasi di industri (AI productivity) dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (AI productivity) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (AI productivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Pengertian aplikasi di industri (AI productivity) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri (AI productivity) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di industri (AI productivity) dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri (AI productivity), kekeliruan khas pembaca adalah tertukar antara aplikasi di industri (AI productivity) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (AI productivity). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (AI productivity) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk aplikasi di industri (AI productivity)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri (AI productivity) pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (AI productivity), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi di industri (AI productivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (AI productivity).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (AI productivity), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di industri (AI productivity) yang memuat aplikasi di industri (AI productivity): diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada aplikasi di industri (AI productivity) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (AI productivity) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (AI productivity), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (AI productivity) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi di industri (AI productivity) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di industri (AI productivity) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (AI productivity). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (AI productivity) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk aplikasi di industri (AI productivity)</li>
    <li>Pokok kegagalan model aplikasi di industri (AI productivity) pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (AI productivity) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi di industri (AI productivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (AI productivity) bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (AI productivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di industri (AI productivity) diambil kasus yang memuat aplikasi di industri (AI productivity), lalu aplikasi di industri (AI productivity) dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (AI productivity) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (AI productivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri (AI productivity)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di industri (AI productivity) dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (AI productivity). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (AI productivity) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri (AI productivity) dalam model teoretis untuk aplikasi di industri (AI productivity)</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (AI productivity) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (aplikasi di industri (AI productivity)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di industri (AI productivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (AI productivity) diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (AI productivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (AI productivity) dari awal sampai akhir: rumusan soal, penerapan pakem embedding kalimat untuk temu kembali berbeda dari embedding token pada aplikasi di industri (AI productivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (AI productivity) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (AI productivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (AI productivity) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (AI productivity) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi di industri (AI productivity). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem prompt mengubah konteks; pralatih mengubah parameter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (AI productivity). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (AI productivity) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri (AI productivity) dalam model teoretis untuk aplikasi di industri (AI productivity)</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (AI productivity) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (AI productivity) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di industri (AI productivity), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (AI productivity) bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (AI productivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di industri (AI productivity) diambil kasus yang memuat aplikasi di industri (AI productivity), lalu aplikasi di industri (AI productivity) dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (AI productivity) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (AI productivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi di industri (AI productivity) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi: alur kerja AI, agent)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di industri (AI productivity) dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Bukti dan data mengenai aplikasi: alur kerja AI, agent)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent); Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah; Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi: alur kerja AI, agent) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: alur kerja AI, agent). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: alur kerja AI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: alur kerja AI dalam bukti dan data mengenai aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi: alur kerja AI, agent) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: alur kerja AI, agent) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi: alur kerja AI, agent). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi: alur kerja AI, agent) dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: alur kerja AI, agent). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: alur kerja AI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai aplikasi: alur kerja AI, agent)</li>
    <li>Pokok hubungan dasar aplikasi: alur kerja AI pada subbab ini</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: alur kerja AI, agent), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — aplikasi: alur kerja AI; agent) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi: alur kerja AI, agent). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: alur kerja AI, agent).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: alur kerja AI, agent), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi: alur kerja AI, agent) yang memuat aplikasi: alur kerja AI: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada aplikasi: alur kerja AI, agent) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: alur kerja AI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: alur kerja AI, agent), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: alur kerja AI, agent) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (halusinasi adalah masalah keandalan sistem, bukan sekadar model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: alur kerja AI, agent). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: alur kerja AI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: alur kerja AI dalam bukti dan data mengenai aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: alur kerja AI, agent), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (aplikasi: alur kerja AI; agent)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi: alur kerja AI, agent) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: alur kerja AI, agent).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: alur kerja AI, agent), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi: alur kerja AI, agent) yang memuat aplikasi: alur kerja AI: diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada aplikasi: alur kerja AI, agent) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: alur kerja AI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: alur kerja AI, agent), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi: alur kerja AI, agent) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: alur kerja AI, agent) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pralatih mempelajari prediksi token berikutnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: alur kerja AI, agent). Pada akhir subbab, pembaca sanggup membedakan aplikasi: alur kerja AI dari agent) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi: alur kerja AI, agent).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: alur kerja AI dalam bukti dan data mengenai aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: alur kerja AI, agent), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: alur kerja AI, agent).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: alur kerja AI, agent), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi: alur kerja AI, agent) yang memuat aplikasi: alur kerja AI: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada aplikasi: alur kerja AI, agent) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: alur kerja AI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: alur kerja AI, agent), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi: alur kerja AI, agent) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: alur kerja AI, agent). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: alur kerja AI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: alur kerja AI dalam bukti dan data mengenai aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: alur kerja AI, agent), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Istilah penyusunnya — aplikasi: alur kerja AI; agent) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi: alur kerja AI, agent). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: alur kerja AI, agent).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: alur kerja AI, agent), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi: alur kerja AI, agent) yang memuat aplikasi: alur kerja AI: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada aplikasi: alur kerja AI, agent) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: alur kerja AI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: alur kerja AI, agent), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi: alur kerja AI, agent) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: alur kerja AI, agent). Pada akhir subbab, pembaca sanggup membedakan aplikasi: alur kerja AI dari agent) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi: alur kerja AI, agent).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: alur kerja AI dalam bukti dan data mengenai aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: alur kerja AI, agent), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: alur kerja AI, agent).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: alur kerja AI, agent), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi: alur kerja AI, agent) yang memuat aplikasi: alur kerja AI: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada aplikasi: alur kerja AI, agent) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: alur kerja AI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: alur kerja AI, agent), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: alur kerja AI, agent) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (50 token virtual menambah hanya 0,2 juta parameter Mistral-7B); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: alur kerja AI, agent). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: alur kerja AI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: alur kerja AI dalam bukti dan data mengenai aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: alur kerja AI, agent) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Istilah penyusunnya — aplikasi: alur kerja AI; agent) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi: alur kerja AI, agent). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: alur kerja AI, agent) diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: alur kerja AI, agent) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: alur kerja AI dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada aplikasi: alur kerja AI, agent), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: alur kerja AI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: alur kerja AI, agent) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi: alur kerja AI, agent) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent)". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: alur kerja AI, agent) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini; Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent); Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: alur kerja AI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: alur kerja AI dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (aplikasi: alur kerja AI; agent)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: alur kerja AI, agent) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent) dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: alur kerja AI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: alur kerja AI dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — aplikasi: alur kerja AI; agent) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent) dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: alur kerja AI, agent), kekeliruan khas pembaca adalah tertukar antara aplikasi: alur kerja AI dan agent), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: alur kerja AI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi: alur kerja AI pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: alur kerja AI, agent), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Unsur istilah yang menyusunnya (aplikasi: alur kerja AI; agent)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: alur kerja AI, agent).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: alur kerja AI, agent), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent) yang memuat aplikasi: alur kerja AI: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada aplikasi: alur kerja AI, agent) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: alur kerja AI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: alur kerja AI, agent), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: alur kerja AI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: alur kerja AI dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Unsur istilah yang menyusunnya (aplikasi: alur kerja AI; agent)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent) dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Pada akhir subbab, pembaca sanggup membedakan aplikasi: alur kerja AI dari agent) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: alur kerja AI dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: alur kerja AI, agent) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi: alur kerja AI; agent) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: alur kerja AI, agent) diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: alur kerja AI, agent) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: alur kerja AI dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada aplikasi: alur kerja AI, agent), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: alur kerja AI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: alur kerja AI, agent) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: alur kerja AI, agent) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: alur kerja AI, agent) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pralatih mempelajari prediksi token berikutnya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: alur kerja AI — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: alur kerja AI, agent) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — aplikasi: alur kerja AI; agent) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: alur kerja AI, agent) diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: alur kerja AI, agent) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: alur kerja AI dari awal sampai akhir: rumusan soal, penerapan pakem embedding kalimat untuk temu kembali berbeda dari embedding token pada aplikasi: alur kerja AI, agent), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: alur kerja AI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: alur kerja AI, agent) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: alur kerja AI, agent) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: alur kerja AI — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: alur kerja AI dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: alur kerja AI, agent), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: alur kerja AI, agent).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: alur kerja AI, agent), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent) yang memuat aplikasi: alur kerja AI: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada aplikasi: alur kerja AI, agent) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: alur kerja AI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: alur kerja AI, agent), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang aplikasi: alur kerja AI, agent) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini; Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent); Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent); Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: alur kerja AI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: alur kerja AI dalam besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: alur kerja AI, agent) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent). Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent) dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: alur kerja AI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: alur kerja AI dalam besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: alur kerja AI, agent), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Istilah penyusunnya — aplikasi: alur kerja AI; agent) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: alur kerja AI, agent).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: alur kerja AI, agent), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent) yang memuat aplikasi: alur kerja AI: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada aplikasi: alur kerja AI, agent) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: alur kerja AI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: alur kerja AI, agent), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi: alur kerja AI, agent) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: alur kerja AI, agent) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (suhu dan top-p mengubah dekoding, bukan pengetahuan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: alur kerja AI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: alur kerja AI dalam besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent) dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent). Pada akhir subbab, pembaca sanggup membedakan aplikasi: alur kerja AI dari agent) dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: alur kerja AI dalam besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: alur kerja AI, agent), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (aplikasi: alur kerja AI; agent)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: alur kerja AI, agent).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: alur kerja AI, agent), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent) yang memuat aplikasi: alur kerja AI: diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada aplikasi: alur kerja AI, agent) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: alur kerja AI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: alur kerja AI, agent), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: alur kerja AI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI dalam besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — suhu dan top-p mengubah dekoding, bukan pengetahuan. Istilah penyusunnya — aplikasi: alur kerja AI; agent) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent) untuk dipakai pada bab berikutnya, "Teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi: alur kerja AI, agent) dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought; Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought; Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata; Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought. Pada akhir subbab, pembaca sanggup membedakan prompt engineering (zero-shot dari few-shot dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok hubungan dasar prompt engineering (zero-shot pada subbab ini</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: prompt engineering (zero-shot, few-shot, chain-of-thought dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — prompt engineering (zero-shot; few-shot; chain-of-thought — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada prompt engineering (zero-shot, few-shot, chain-of-thought bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal prompt engineering (zero-shot, few-shot, chain-of-thought dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought diambil kasus yang memuat prompt engineering (zero-shot, lalu prompt engineering (zero-shot, few-shot, chain-of-thought dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data prompt engineering (zero-shot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga prompt engineering (zero-shot, few-shot, chain-of-thought harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, prompt engineering (zero-shot, few-shot, chain-of-thought meletakkan bekal bagi seluruh rangkaian teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada prompt engineering (zero-shot, few-shot, chain-of-thought, kekeliruan khas pembaca adalah tertukar antara prompt engineering (zero-shot dan few-shot, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok prompt engineering (zero-shot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung prompt engineering (zero-shot pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — prompt engineering (zero-shot; few-shot; chain-of-thought — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai prompt engineering (zero-shot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan prompt engineering (zero-shot dalam teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada kasus nyata pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — prompt engineering (zero-shot; few-shot; chain-of-thought — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada prompt engineering (zero-shot, few-shot, chain-of-thought ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (embedding kalimat untuk temu kembali berbeda dari embedding token); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai prompt engineering (zero-shot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai prompt engineering (zero-shot dalam teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: prompt engineering (zero-shot, few-shot, chain-of-thought dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (prompt engineering (zero-shot; few-shot; chain-of-thought) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada prompt engineering (zero-shot, few-shot, chain-of-thought bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal prompt engineering (zero-shot, few-shot, chain-of-thought dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought diambil kasus yang memuat prompt engineering (zero-shot, lalu prompt engineering (zero-shot, few-shot, chain-of-thought dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data prompt engineering (zero-shot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga prompt engineering (zero-shot, few-shot, chain-of-thought harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada prompt engineering (zero-shot, few-shot, chain-of-thought, kekeliruan khas pembaca adalah tertukar antara prompt engineering (zero-shot dan few-shot, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought. Pada akhir subbab, pembaca sanggup membedakan prompt engineering (zero-shot dari few-shot dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot dalam teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti prompt engineering (zero-shot, few-shot, chain-of-thought sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (prompt engineering (zero-shot; few-shot; chain-of-thought) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur prompt engineering (zero-shot, few-shot, chain-of-thought diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi prompt engineering (zero-shot, few-shot, chain-of-thought pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus prompt engineering (zero-shot dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada prompt engineering (zero-shot, few-shot, chain-of-thought, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data prompt engineering (zero-shot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang prompt engineering (zero-shot, few-shot, chain-of-thought dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Sintesis sementara mengenai prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil prompt engineering (zero-shot, few-shot, chain-of-thought sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought. Pada akhir subbab, pembaca sanggup membedakan prompt engineering (zero-shot dari few-shot dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai prompt engineering (zero-shot dalam teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: prompt engineering (zero-shot, few-shot, chain-of-thought dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — prompt engineering (zero-shot; few-shot; chain-of-thought — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada prompt engineering (zero-shot, few-shot, chain-of-thought bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal prompt engineering (zero-shot, few-shot, chain-of-thought dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought diambil kasus yang memuat prompt engineering (zero-shot, lalu prompt engineering (zero-shot, few-shot, chain-of-thought dikerjakan mengikuti pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data prompt engineering (zero-shot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga prompt engineering (zero-shot, few-shot, chain-of-thought harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada aplikasi di industri (AI productivity)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan teknik analisis terkait prompt engineering (zero-shot, few-shot, chain-of-thought dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Besaran dan hubungan kunci pada aplikasi di industri (AI productivity)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi di industri (AI productivity); Penerapan aplikasi di industri (AI productivity) pada kasus nyata; Pertanyaan terbuka terkait aplikasi di industri (AI productivity); Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi di industri (AI productivity) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di industri (AI productivity). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (AI productivity) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada aplikasi di industri (AI productivity)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri (AI productivity) pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (AI productivity) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi di industri (AI productivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (AI productivity) diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (AI productivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (AI productivity) dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada aplikasi di industri (AI productivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (AI productivity) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (AI productivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi di industri (AI productivity). Ruang subbab berikutnya ("Penerapan aplikasi di industri (AI productivity) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (AI productivity) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada aplikasi di industri (AI productivity). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri (AI productivity) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (AI productivity) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi di industri (AI productivity) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di industri (AI productivity). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (AI productivity) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi di industri (AI productivity).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri (AI productivity) pada kasus nyata dalam besaran dan hubungan kunci pada aplikasi di industri (AI productivity)</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (AI productivity) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi di industri (AI productivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (AI productivity) diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (AI productivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (AI productivity) dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada aplikasi di industri (AI productivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (AI productivity) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (AI productivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi di industri (AI productivity) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri (AI productivity)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (AI productivity) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (AI productivity) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada aplikasi di industri (AI productivity). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem embedding kalimat untuk temu kembali berbeda dari embedding token, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di industri (AI productivity). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (AI productivity) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri (AI productivity) dalam besaran dan hubungan kunci pada aplikasi di industri (AI productivity)</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (AI productivity) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Unsur istilah yang menyusunnya (aplikasi di industri (AI productivity)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi di industri (AI productivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (AI productivity) diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (AI productivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (AI productivity) dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada aplikasi di industri (AI productivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (AI productivity) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (AI productivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi di industri (AI productivity) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi di industri (AI productivity) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri (AI productivity) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (AI productivity) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di industri (AI productivity). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (AI productivity) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri (AI productivity) dalam besaran dan hubungan kunci pada aplikasi di industri (AI productivity)</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (AI productivity) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (AI productivity) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi di industri (AI productivity), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (AI productivity) diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (AI productivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (AI productivity) dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada aplikasi di industri (AI productivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (AI productivity) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (AI productivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri (AI productivity)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (AI productivity) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di industri (AI productivity). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (AI productivity) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity) dalam besaran dan hubungan kunci pada aplikasi di industri (AI productivity)</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (AI productivity) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (aplikasi di industri (AI productivity)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi di industri (AI productivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (AI productivity) diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (AI productivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (AI productivity) dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada aplikasi di industri (AI productivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (AI productivity) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (AI productivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (AI productivity) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (AI productivity) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada aplikasi di industri (AI productivity). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem embedding kalimat untuk temu kembali berbeda dari embedding token, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di industri (AI productivity). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (AI productivity) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri (AI productivity) dalam besaran dan hubungan kunci pada aplikasi di industri (AI productivity)</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (AI productivity) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — suhu dan top-p mengubah dekoding, bukan pengetahuan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (AI productivity) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi di industri (AI productivity), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (AI productivity) bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (AI productivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi di industri (AI productivity) diambil kasus yang memuat aplikasi di industri (AI productivity), lalu aplikasi di industri (AI productivity) dikerjakan mengikuti pakem prompt mengubah konteks; pralatih mengubah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (AI productivity) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (AI productivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada aplikasi di industri (AI productivity) untuk dipakai pada bab berikutnya, "Model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi di industri (AI productivity) dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui batas keabsahan dan kegagalan model prompt engineering (zero-shot, few-shot, chain-of-thought; Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought; Sejarah singkat pemahaman tentang prompt engineering (zero-shot, few-shot, chain-of-thought; Teknik pengukuran yang terkait dengan prompt engineering (zero-shot, few-shot, chain-of-thought. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok prompt engineering (zero-shot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok kegagalan model prompt engineering (zero-shot pada subbab ini</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — prompt engineering (zero-shot; few-shot; chain-of-thought — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, prompt engineering (zero-shot, few-shot, chain-of-thought meletakkan bekal bagi seluruh rangkaian model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil prompt engineering (zero-shot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai prompt engineering (zero-shot dalam model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: prompt engineering (zero-shot, few-shot, chain-of-thought dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — prompt engineering (zero-shot; few-shot; chain-of-thought — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada prompt engineering (zero-shot, few-shot, chain-of-thought bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal prompt engineering (zero-shot, few-shot, chain-of-thought dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought diambil kasus yang memuat prompt engineering (zero-shot, lalu prompt engineering (zero-shot, few-shot, chain-of-thought dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data prompt engineering (zero-shot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga prompt engineering (zero-shot, few-shot, chain-of-thought harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Sejarah singkat pemahaman tentang prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada prompt engineering (zero-shot, few-shot, chain-of-thought, kekeliruan khas pembaca adalah tertukar antara prompt engineering (zero-shot dan few-shot, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil prompt engineering (zero-shot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang prompt engineering (zero-shot dalam model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti prompt engineering (zero-shot, few-shot, chain-of-thought sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (prompt engineering (zero-shot; few-shot; chain-of-thought) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur prompt engineering (zero-shot, few-shot, chain-of-thought diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi prompt engineering (zero-shot, few-shot, chain-of-thought pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus prompt engineering (zero-shot dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada prompt engineering (zero-shot, few-shot, chain-of-thought, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data prompt engineering (zero-shot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang prompt engineering (zero-shot, few-shot, chain-of-thought dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil prompt engineering (zero-shot, few-shot, chain-of-thought sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok prompt engineering (zero-shot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan prompt engineering (zero-shot dalam model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: prompt engineering (zero-shot, few-shot, chain-of-thought dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (prompt engineering (zero-shot; few-shot; chain-of-thought) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada prompt engineering (zero-shot, few-shot, chain-of-thought bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal prompt engineering (zero-shot, few-shot, chain-of-thought dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought diambil kasus yang memuat prompt engineering (zero-shot, lalu prompt engineering (zero-shot, few-shot, chain-of-thought dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data prompt engineering (zero-shot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga prompt engineering (zero-shot, few-shot, chain-of-thought harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada prompt engineering (zero-shot, few-shot, chain-of-thought, kekeliruan khas pembaca adalah tertukar antara prompt engineering (zero-shot dan few-shot, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought. Pada akhir subbab, pembaca sanggup membedakan prompt engineering (zero-shot dari few-shot dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot dalam model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (prompt engineering (zero-shot; few-shot; chain-of-thought) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk prompt engineering (zero-shot, few-shot, chain-of-thought untuk dipakai pada bab berikutnya, "Aplikasi: alur kerja AI, agent)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Aplikasi: alur kerja AI, agent)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent); Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent); Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi: alur kerja AI, agent) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian aplikasi: alur kerja AI, agent). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: alur kerja AI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam aplikasi: alur kerja AI, agent)</li>
    <li>Pokok hubungan dasar aplikasi: alur kerja AI pada subbab ini</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: alur kerja AI, agent) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: alur kerja AI, agent) diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: alur kerja AI, agent) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: alur kerja AI dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada aplikasi: alur kerja AI, agent), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: alur kerja AI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: alur kerja AI, agent) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi: alur kerja AI, agent) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: alur kerja AI, agent) meletakkan bekal bagi seluruh rangkaian aplikasi: alur kerja AI, agent). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: alur kerja AI, agent) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: alur kerja AI, agent) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam aplikasi: alur kerja AI, agent). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem prompt mengubah konteks; pralatih mengubah parameter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian aplikasi: alur kerja AI, agent). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: alur kerja AI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi: alur kerja AI dalam aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Unsur istilah yang menyusunnya (aplikasi: alur kerja AI; agent)) diurai lebih dulu, sebab kekeliruan pada aplikasi: alur kerja AI, agent) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi: alur kerja AI, agent) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan aplikasi: alur kerja AI, agent) dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: alur kerja AI, agent), kekeliruan khas pembaca adalah tertukar antara aplikasi: alur kerja AI dan agent), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian aplikasi: alur kerja AI, agent). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: alur kerja AI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: alur kerja AI dalam aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: alur kerja AI, agent), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: alur kerja AI, agent).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: alur kerja AI, agent), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi: alur kerja AI, agent) yang memuat aplikasi: alur kerja AI: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada aplikasi: alur kerja AI, agent) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: alur kerja AI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: alur kerja AI, agent), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: alur kerja AI, agent) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (embedding kalimat untuk temu kembali berbeda dari embedding token); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian aplikasi: alur kerja AI, agent). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: alur kerja AI — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: alur kerja AI dalam aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: alur kerja AI, agent) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Istilah penyusunnya — aplikasi: alur kerja AI; agent) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi: alur kerja AI, agent). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: alur kerja AI, agent) diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: alur kerja AI, agent) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: alur kerja AI dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada aplikasi: alur kerja AI, agent), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: alur kerja AI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: alur kerja AI, agent) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: alur kerja AI, agent) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: alur kerja AI, agent) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam aplikasi: alur kerja AI, agent). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian aplikasi: alur kerja AI, agent). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: alur kerja AI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI dalam aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi: alur kerja AI, agent) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan aplikasi: alur kerja AI, agent) dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian prompt engineering (zero-shot, few-shot, chain-of-thought dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought; Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought; Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian prompt engineering (zero-shot, few-shot, chain-of-thought dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok prompt engineering (zero-shot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian prompt engineering (zero-shot dalam perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (prompt engineering (zero-shot; few-shot; chain-of-thought) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, prompt engineering (zero-shot, few-shot, chain-of-thought meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai prompt engineering (zero-shot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok hubungan dasar prompt engineering (zero-shot pada subbab ini</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti prompt engineering (zero-shot, few-shot, chain-of-thought sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (prompt engineering (zero-shot; few-shot; chain-of-thought) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur prompt engineering (zero-shot, few-shot, chain-of-thought diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi prompt engineering (zero-shot, few-shot, chain-of-thought pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus prompt engineering (zero-shot dari awal sampai akhir: rumusan soal, penerapan pakem embedding kalimat untuk temu kembali berbeda dari embedding token pada prompt engineering (zero-shot, few-shot, chain-of-thought, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data prompt engineering (zero-shot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang prompt engineering (zero-shot, few-shot, chain-of-thought dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian prompt engineering (zero-shot, few-shot, chain-of-thought dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian prompt engineering (zero-shot, few-shot, chain-of-thought dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil prompt engineering (zero-shot, few-shot, chain-of-thought sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada prompt engineering (zero-shot, few-shot, chain-of-thought rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought. Pada akhir subbab, pembaca sanggup membedakan prompt engineering (zero-shot dari few-shot dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung prompt engineering (zero-shot pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: prompt engineering (zero-shot, few-shot, chain-of-thought dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — prompt engineering (zero-shot; few-shot; chain-of-thought — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada prompt engineering (zero-shot, few-shot, chain-of-thought bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal prompt engineering (zero-shot, few-shot, chain-of-thought dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought diambil kasus yang memuat prompt engineering (zero-shot, lalu prompt engineering (zero-shot, few-shot, chain-of-thought dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data prompt engineering (zero-shot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga prompt engineering (zero-shot, few-shot, chain-of-thought harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai prompt engineering (zero-shot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai prompt engineering (zero-shot dalam perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: prompt engineering (zero-shot, few-shot, chain-of-thought dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — prompt engineering (zero-shot; few-shot; chain-of-thought — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada prompt engineering (zero-shot, few-shot, chain-of-thought bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal prompt engineering (zero-shot, few-shot, chain-of-thought dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought diambil kasus yang memuat prompt engineering (zero-shot, lalu prompt engineering (zero-shot, few-shot, chain-of-thought dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data prompt engineering (zero-shot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga prompt engineering (zero-shot, few-shot, chain-of-thought harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada prompt engineering (zero-shot, few-shot, chain-of-thought, kekeliruan khas pembaca adalah tertukar antara prompt engineering (zero-shot dan few-shot, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai prompt engineering (zero-shot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot dalam perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — prompt engineering (zero-shot; few-shot; chain-of-thought — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami prompt engineering (zero-shot, few-shot, chain-of-thought untuk dipakai pada bab berikutnya, "Aplikasi di industri (AI productivity)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Aplikasi di industri (AI productivity)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di industri (AI productivity); Bukti, data, dan contoh pendukung aplikasi di industri (AI productivity); Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity); Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi di industri (AI productivity) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian aplikasi di industri (AI productivity). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (AI productivity) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam aplikasi di industri (AI productivity)</li>
    <li>Pokok hubungan dasar aplikasi di industri (AI productivity) pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (AI productivity) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Unsur istilah yang menyusunnya (aplikasi di industri (AI productivity)) diurai lebih dulu, sebab kekeliruan pada aplikasi di industri (AI productivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (AI productivity) bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (AI productivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi di industri (AI productivity) diambil kasus yang memuat aplikasi di industri (AI productivity), lalu aplikasi di industri (AI productivity) dikerjakan mengikuti pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (AI productivity) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (AI productivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri (AI productivity) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (AI productivity) meletakkan bekal bagi seluruh rangkaian aplikasi di industri (AI productivity). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan aplikasi di industri (AI productivity) dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri (AI productivity), kekeliruan khas pembaca adalah tertukar antara aplikasi di industri (AI productivity) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian aplikasi di industri (AI productivity). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (AI productivity) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam aplikasi di industri (AI productivity)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri (AI productivity) pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (AI productivity) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi di industri (AI productivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (AI productivity) bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (AI productivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi di industri (AI productivity) diambil kasus yang memuat aplikasi di industri (AI productivity), lalu aplikasi di industri (AI productivity) dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (AI productivity) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (AI productivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri (AI productivity)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan aplikasi di industri (AI productivity) dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian aplikasi di industri (AI productivity). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (AI productivity) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi di industri (AI productivity).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam aplikasi di industri (AI productivity)</li>
    <li>Pokok kegagalan model aplikasi di industri (AI productivity) pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (AI productivity), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (AI productivity) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi di industri (AI productivity), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (AI productivity).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (AI productivity), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di industri (AI productivity) yang memuat aplikasi di industri (AI productivity): diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada aplikasi di industri (AI productivity) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (AI productivity) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (AI productivity), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri (AI productivity)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem prompt mengubah konteks; pralatih mengubah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian aplikasi di industri (AI productivity). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (AI productivity) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri (AI productivity) dalam aplikasi di industri (AI productivity)</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (AI productivity), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (AI productivity) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi di industri (AI productivity), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (AI productivity).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (AI productivity), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di industri (AI productivity) yang memuat aplikasi di industri (AI productivity): diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada aplikasi di industri (AI productivity) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (AI productivity) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (AI productivity), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri (AI productivity) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (suhu dan top-p mengubah dekoding, bukan pengetahuan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian aplikasi di industri (AI productivity). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (AI productivity) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri (AI productivity) dalam aplikasi di industri (AI productivity)</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (AI productivity), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi di industri (AI productivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (AI productivity).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (AI productivity), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di industri (AI productivity) yang memuat aplikasi di industri (AI productivity): diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada aplikasi di industri (AI productivity) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (AI productivity) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (AI productivity), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri (AI productivity) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian aplikasi di industri (AI productivity). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (AI productivity) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi di industri (AI productivity).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity) dalam aplikasi di industri (AI productivity)</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (AI productivity) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (aplikasi di industri (AI productivity)) diurai lebih dulu, sebab kekeliruan pada aplikasi di industri (AI productivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (AI productivity) diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (AI productivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (AI productivity) dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada aplikasi di industri (AI productivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (AI productivity) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (AI productivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (AI productivity) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (AI productivity) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam aplikasi di industri (AI productivity). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pralatih mempelajari prediksi token berikutnya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian aplikasi di industri (AI productivity). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (AI productivity) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi di industri (AI productivity).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri (AI productivity) dalam aplikasi di industri (AI productivity)</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (AI productivity) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (aplikasi di industri (AI productivity)) diurai lebih dulu, sebab kekeliruan pada aplikasi di industri (AI productivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (AI productivity) bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (AI productivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi di industri (AI productivity) diambil kasus yang memuat aplikasi di industri (AI productivity), lalu aplikasi di industri (AI productivity) dikerjakan mengikuti pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (AI productivity) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (AI productivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di industri (AI productivity). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi di industri (AI productivity) untuk dipakai pada bab berikutnya, "Mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan aplikasi di industri (AI productivity) dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought; Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought; Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought; Teknik pengukuran yang terkait dengan prompt engineering (zero-shot, few-shot, chain-of-thought. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil prompt engineering (zero-shot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok hubungan dasar prompt engineering (zero-shot pada subbab ini</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti prompt engineering (zero-shot, few-shot, chain-of-thought sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (prompt engineering (zero-shot; few-shot; chain-of-thought) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur prompt engineering (zero-shot, few-shot, chain-of-thought diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi prompt engineering (zero-shot, few-shot, chain-of-thought pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus prompt engineering (zero-shot dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada prompt engineering (zero-shot, few-shot, chain-of-thought, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data prompt engineering (zero-shot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang prompt engineering (zero-shot, few-shot, chain-of-thought dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, prompt engineering (zero-shot, few-shot, chain-of-thought meletakkan bekal bagi seluruh rangkaian mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil prompt engineering (zero-shot, few-shot, chain-of-thought sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada prompt engineering (zero-shot, few-shot, chain-of-thought rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought. Pada akhir subbab, pembaca sanggup membedakan prompt engineering (zero-shot dari few-shot dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung prompt engineering (zero-shot pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti prompt engineering (zero-shot, few-shot, chain-of-thought sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (prompt engineering (zero-shot; few-shot; chain-of-thought) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur prompt engineering (zero-shot, few-shot, chain-of-thought diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi prompt engineering (zero-shot, few-shot, chain-of-thought pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus prompt engineering (zero-shot dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada prompt engineering (zero-shot, few-shot, chain-of-thought, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data prompt engineering (zero-shot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang prompt engineering (zero-shot, few-shot, chain-of-thought dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil prompt engineering (zero-shot, few-shot, chain-of-thought sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai prompt engineering (zero-shot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai prompt engineering (zero-shot dalam mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — prompt engineering (zero-shot; few-shot; chain-of-thought — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada prompt engineering (zero-shot, few-shot, chain-of-thought ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (halusinasi adalah masalah keandalan sistem, bukan sekadar model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil prompt engineering (zero-shot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan prompt engineering (zero-shot dalam mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (prompt engineering (zero-shot; few-shot; chain-of-thought) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada prompt engineering (zero-shot, few-shot, chain-of-thought ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pralatih mempelajari prediksi token berikutnya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok prompt engineering (zero-shot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot dalam mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (prompt engineering (zero-shot; few-shot; chain-of-thought) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Sintesis sementara mengenai prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok prompt engineering (zero-shot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai prompt engineering (zero-shot dalam mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — prompt engineering (zero-shot; few-shot; chain-of-thought — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik prompt engineering (zero-shot, few-shot, chain-of-thought untuk dipakai pada bab berikutnya, "Keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di industri (AI productivity); Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity); Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity); Pertanyaan terbuka terkait aplikasi di industri (AI productivity). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (AI productivity) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar aplikasi di industri (AI productivity) pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (AI productivity) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (AI productivity) bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (AI productivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi di industri (AI productivity), lalu aplikasi di industri (AI productivity) dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (AI productivity) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (AI productivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (AI productivity) meletakkan bekal bagi seluruh rangkaian keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri (AI productivity), kekeliruan khas pembaca adalah tertukar antara aplikasi di industri (AI productivity) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (AI productivity) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model aplikasi di industri (AI productivity) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (AI productivity) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — embedding kalimat untuk temu kembali berbeda dari embedding token. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (AI productivity) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (AI productivity) bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (AI productivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi di industri (AI productivity), lalu aplikasi di industri (AI productivity) dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (AI productivity) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (AI productivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri (AI productivity)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (AI productivity) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri (AI productivity) dalam keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (AI productivity), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (AI productivity).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (AI productivity), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini yang memuat aplikasi di industri (AI productivity): diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada aplikasi di industri (AI productivity) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (AI productivity) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (AI productivity), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri (AI productivity) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (50 token virtual menambah hanya 0,2 juta parameter Mistral-7B); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (AI productivity) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri (AI productivity) dalam keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (AI productivity), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (aplikasi di industri (AI productivity)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (AI productivity).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (AI productivity), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini yang memuat aplikasi di industri (AI productivity): diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada aplikasi di industri (AI productivity) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (AI productivity) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (AI productivity), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (AI productivity) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity) dalam keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (AI productivity) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Unsur istilah yang menyusunnya (aplikasi di industri (AI productivity)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (AI productivity) diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (AI productivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (AI productivity) dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada aplikasi di industri (AI productivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (AI productivity) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (AI productivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri (AI productivity)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri (AI productivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (AI productivity) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (AI productivity) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi di industri (AI productivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (AI productivity) secara tepat dalam rangkaian keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (AI productivity) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri (AI productivity) dalam keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (AI productivity), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Istilah penyusunnya — aplikasi di industri (AI productivity) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (AI productivity).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (AI productivity), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini yang memuat aplikasi di industri (AI productivity): diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada aplikasi di industri (AI productivity) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (AI productivity) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (AI productivity), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri (AI productivity)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (AI productivity) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan aplikasi di industri (AI productivity) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent); Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata; Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent); Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: alur kerja AI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar aplikasi: alur kerja AI pada subbab ini</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: alur kerja AI, agent) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: alur kerja AI, agent) diringkas oleh pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: alur kerja AI, agent) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: alur kerja AI dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada aplikasi: alur kerja AI, agent), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: alur kerja AI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: alur kerja AI, agent) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: alur kerja AI, agent) meletakkan bekal bagi seluruh rangkaian keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: alur kerja AI, agent) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: alur kerja AI, agent) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi: alur kerja AI dari agent) dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi: alur kerja AI dalam keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini</li>
    <li>Pokok agent) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: alur kerja AI, agent) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (aplikasi: alur kerja AI; agent)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: alur kerja AI, agent) diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: alur kerja AI, agent) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: alur kerja AI dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada aplikasi: alur kerja AI, agent), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: alur kerja AI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: alur kerja AI, agent) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: alur kerja AI, agent) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: alur kerja AI, agent) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: alur kerja AI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: alur kerja AI dalam keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: alur kerja AI, agent), dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: alur kerja AI, agent).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: alur kerja AI, agent), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini yang memuat aplikasi: alur kerja AI: diketahui dan ditanyakan ditulis lebih dulu, pakem prompt mengubah konteks; pralatih mengubah parameter diterapkan pada aplikasi: alur kerja AI, agent) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: alur kerja AI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: alur kerja AI, agent), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: alur kerja AI — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI dalam keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: alur kerja AI — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: alur kerja AI dalam keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: alur kerja AI, agent) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: suhu dan top-p mengubah dekoding, bukan pengetahuan. Unsur istilah yang menyusunnya (aplikasi: alur kerja AI; agent)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: alur kerja AI, agent) diringkas oleh pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: alur kerja AI, agent) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: alur kerja AI dari awal sampai akhir: rumusan soal, penerapan pakem embedding kalimat untuk temu kembali berbeda dari embedding token pada aplikasi: alur kerja AI, agent), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: alur kerja AI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: alur kerja AI, agent) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan aplikasi: alur kerja AI, agent) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem prompt mengubah konteks; pralatih mengubah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: alur kerja AI, agent) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian prompt engineering (zero-shot, few-shot, chain-of-thought dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought; Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought; Sejarah singkat pemahaman tentang prompt engineering (zero-shot, few-shot, chain-of-thought. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian prompt engineering (zero-shot, few-shot, chain-of-thought dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai prompt engineering (zero-shot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian prompt engineering (zero-shot dalam pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: prompt engineering (zero-shot, few-shot, chain-of-thought dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (prompt engineering (zero-shot; few-shot; chain-of-thought) diurai lebih dulu, sebab kekeliruan pada pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada prompt engineering (zero-shot, few-shot, chain-of-thought bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal prompt engineering (zero-shot, few-shot, chain-of-thought dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought diambil kasus yang memuat prompt engineering (zero-shot, lalu prompt engineering (zero-shot, few-shot, chain-of-thought dikerjakan mengikuti pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data prompt engineering (zero-shot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga prompt engineering (zero-shot, few-shot, chain-of-thought harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, prompt engineering (zero-shot, few-shot, chain-of-thought meletakkan bekal bagi seluruh rangkaian pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought. Pada akhir subbab, pembaca sanggup membedakan prompt engineering (zero-shot dari few-shot dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok hubungan dasar prompt engineering (zero-shot pada subbab ini</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti prompt engineering (zero-shot, few-shot, chain-of-thought sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — prompt engineering (zero-shot; few-shot; chain-of-thought — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur prompt engineering (zero-shot, few-shot, chain-of-thought diringkas oleh pakem kelompok berikut: pralatih mempelajari prediksi token berikutnya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi prompt engineering (zero-shot, few-shot, chain-of-thought pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus prompt engineering (zero-shot dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada prompt engineering (zero-shot, few-shot, chain-of-thought, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data prompt engineering (zero-shot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang prompt engineering (zero-shot, few-shot, chain-of-thought dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Pengertian prompt engineering (zero-shot, few-shot, chain-of-thought dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian prompt engineering (zero-shot, few-shot, chain-of-thought dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil prompt engineering (zero-shot, few-shot, chain-of-thought sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada prompt engineering (zero-shot, few-shot, chain-of-thought rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pralatih mempelajari prediksi token berikutnya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok prompt engineering (zero-shot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung prompt engineering (zero-shot pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti prompt engineering (zero-shot, few-shot, chain-of-thought sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — prompt engineering (zero-shot; few-shot; chain-of-thought — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur prompt engineering (zero-shot, few-shot, chain-of-thought diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi prompt engineering (zero-shot, few-shot, chain-of-thought pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus prompt engineering (zero-shot dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada prompt engineering (zero-shot, few-shot, chain-of-thought, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data prompt engineering (zero-shot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang prompt engineering (zero-shot, few-shot, chain-of-thought dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Sejarah singkat pemahaman tentang prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil prompt engineering (zero-shot, few-shot, chain-of-thought sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought. Pada akhir subbab, pembaca sanggup membedakan prompt engineering (zero-shot dari few-shot dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang prompt engineering (zero-shot dalam pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti prompt engineering (zero-shot, few-shot, chain-of-thought sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (prompt engineering (zero-shot; few-shot; chain-of-thought) diurai lebih dulu, sebab kekeliruan pada pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur prompt engineering (zero-shot, few-shot, chain-of-thought diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi prompt engineering (zero-shot, few-shot, chain-of-thought pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus prompt engineering (zero-shot dari awal sampai akhir: rumusan soal, penerapan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model pada prompt engineering (zero-shot, few-shot, chain-of-thought, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data prompt engineering (zero-shot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang prompt engineering (zero-shot, few-shot, chain-of-thought dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Sintesis sementara mengenai prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil prompt engineering (zero-shot, few-shot, chain-of-thought sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok prompt engineering (zero-shot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai prompt engineering (zero-shot dalam pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti prompt engineering (zero-shot, few-shot, chain-of-thought sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — prompt engineering (zero-shot; few-shot; chain-of-thought — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur prompt engineering (zero-shot, few-shot, chain-of-thought diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi prompt engineering (zero-shot, few-shot, chain-of-thought pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus prompt engineering (zero-shot dari awal sampai akhir: rumusan soal, penerapan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B pada prompt engineering (zero-shot, few-shot, chain-of-thought, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data prompt engineering (zero-shot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang prompt engineering (zero-shot, few-shot, chain-of-thought dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: prompt engineering (zero-shot, few-shot, chain-of-thought untuk dipakai pada bab berikutnya, "Prompt engineering (zero-shot, few-shot, chain-of-thought". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil prompt engineering (zero-shot, few-shot, chain-of-thought sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Prompt engineering (zero-shot, few-shot, chain-of-thought</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui mekanisme prompt engineering (zero-shot, few-shot, chain-of-thought langkah demi langkah; Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought; Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata; Batas keabsahan dan kegagalan model prompt engineering (zero-shot, few-shot, chain-of-thought. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan prompt engineering (zero-shot, few-shot, chain-of-thought sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme prompt engineering (zero-shot, few-shot, chain-of-thought langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian prompt engineering (zero-shot, few-shot, chain-of-thought. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai prompt engineering (zero-shot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme prompt engineering (zero-shot dalam prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought langkah demi langkah pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — prompt engineering (zero-shot; few-shot; chain-of-thought — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di prompt engineering (zero-shot, few-shot, chain-of-thought, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang prompt engineering (zero-shot, few-shot, chain-of-thought yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, prompt engineering (zero-shot, few-shot, chain-of-thought meletakkan bekal bagi seluruh rangkaian prompt engineering (zero-shot, few-shot, chain-of-thought. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada prompt engineering (zero-shot, few-shot, chain-of-thought ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (halusinasi adalah masalah keandalan sistem, bukan sekadar model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian prompt engineering (zero-shot, few-shot, chain-of-thought. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil prompt engineering (zero-shot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung prompt engineering (zero-shot pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: prompt engineering (zero-shot, few-shot, chain-of-thought dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — prompt engineering (zero-shot; few-shot; chain-of-thought — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di prompt engineering (zero-shot, few-shot, chain-of-thought, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada prompt engineering (zero-shot, few-shot, chain-of-thought bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal prompt engineering (zero-shot, few-shot, chain-of-thought dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi prompt engineering (zero-shot, few-shot, chain-of-thought diambil kasus yang memuat prompt engineering (zero-shot, lalu prompt engineering (zero-shot, few-shot, chain-of-thought dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data prompt engineering (zero-shot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga prompt engineering (zero-shot, few-shot, chain-of-thought harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Mekanisme prompt engineering (zero-shot, few-shot, chain-of-thought langkah demi langkah") dan subbab berikutnya ("Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme prompt engineering (zero-shot, few-shot, chain-of-thought langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan prompt engineering (zero-shot, few-shot, chain-of-thought dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian prompt engineering (zero-shot, few-shot, chain-of-thought. Pada akhir subbab, pembaca sanggup membedakan prompt engineering (zero-shot dari few-shot dan memilih pendekatan yang tepat untuk masing-masing di dalam prompt engineering (zero-shot, few-shot, chain-of-thought.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan prompt engineering (zero-shot dalam prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada kasus nyata pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti prompt engineering (zero-shot, few-shot, chain-of-thought sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — prompt engineering (zero-shot; few-shot; chain-of-thought — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam prompt engineering (zero-shot, few-shot, chain-of-thought. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur prompt engineering (zero-shot, few-shot, chain-of-thought diringkas oleh pakem kelompok berikut: embedding kalimat untuk temu kembali berbeda dari embedding token. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi prompt engineering (zero-shot, few-shot, chain-of-thought pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus prompt engineering (zero-shot dari awal sampai akhir: rumusan soal, penerapan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan pada prompt engineering (zero-shot, few-shot, chain-of-thought, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data prompt engineering (zero-shot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang prompt engineering (zero-shot, few-shot, chain-of-thought dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Batas keabsahan dan kegagalan model prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pralatih mempelajari prediksi token berikutnya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil prompt engineering (zero-shot, few-shot, chain-of-thought sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada prompt engineering (zero-shot, few-shot, chain-of-thought rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam prompt engineering (zero-shot, few-shot, chain-of-thought. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem embedding kalimat untuk temu kembali berbeda dari embedding token, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian prompt engineering (zero-shot, few-shot, chain-of-thought. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok prompt engineering (zero-shot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok kegagalan model prompt engineering (zero-shot pada subbab ini</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: prompt engineering (zero-shot, few-shot, chain-of-thought dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — prompt engineering (zero-shot; few-shot; chain-of-thought — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di prompt engineering (zero-shot, few-shot, chain-of-thought, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada prompt engineering (zero-shot, few-shot, chain-of-thought bertumpu pada pakem kelompok ini: pralatih mempelajari prediksi token berikutnya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal prompt engineering (zero-shot, few-shot, chain-of-thought dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi prompt engineering (zero-shot, few-shot, chain-of-thought diambil kasus yang memuat prompt engineering (zero-shot, lalu prompt engineering (zero-shot, few-shot, chain-of-thought dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data prompt engineering (zero-shot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga prompt engineering (zero-shot, few-shot, chain-of-thought harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini prompt engineering (zero-shot, few-shot, chain-of-thought dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan prompt engineering (zero-shot, few-shot, chain-of-thought dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian prompt engineering (zero-shot, few-shot, chain-of-thought. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok prompt engineering (zero-shot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai prompt engineering (zero-shot dalam prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (prompt engineering (zero-shot; few-shot; chain-of-thought) diurai lebih dulu, sebab kekeliruan pada prompt engineering (zero-shot, few-shot, chain-of-thought umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang prompt engineering (zero-shot, few-shot, chain-of-thought yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Pertanyaan terbuka terkait prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada prompt engineering (zero-shot, few-shot, chain-of-thought ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (halusinasi adalah masalah keandalan sistem, bukan sekadar model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian prompt engineering (zero-shot, few-shot, chain-of-thought. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil prompt engineering (zero-shot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait prompt engineering (zero-shot dalam prompt engineering (zero-shot, few-shot, chain-of-thought</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: prompt engineering (zero-shot, few-shot, chain-of-thought dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — prompt engineering (zero-shot; few-shot; chain-of-thought — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di prompt engineering (zero-shot, few-shot, chain-of-thought, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada prompt engineering (zero-shot, few-shot, chain-of-thought bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal prompt engineering (zero-shot, few-shot, chain-of-thought dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi prompt engineering (zero-shot, few-shot, chain-of-thought diambil kasus yang memuat prompt engineering (zero-shot, lalu prompt engineering (zero-shot, few-shot, chain-of-thought dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data prompt engineering (zero-shot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga prompt engineering (zero-shot, few-shot, chain-of-thought harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam prompt engineering (zero-shot, few-shot, chain-of-thought. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal prompt engineering (zero-shot, few-shot, chain-of-thought untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan aplikasi: alur kerja AI, agent)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan prompt engineering (zero-shot, few-shot, chain-of-thought dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Contoh penerapan gagasan aplikasi: alur kerja AI, agent)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent); Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aplikasi: alur kerja AI, agent) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi: alur kerja AI, agent). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: alur kerja AI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: alur kerja AI dalam contoh penerapan gagasan aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (aplikasi: alur kerja AI; agent)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi: alur kerja AI, agent) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi: alur kerja AI, agent). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: alur kerja AI, agent) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan aplikasi: alur kerja AI, agent). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi: alur kerja AI, agent) dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: alur kerja AI, agent), kekeliruan khas pembaca adalah tertukar antara aplikasi: alur kerja AI dan agent), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi: alur kerja AI, agent). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: alur kerja AI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan aplikasi: alur kerja AI, agent)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi: alur kerja AI pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — pralatih mempelajari prediksi token berikutnya. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi: alur kerja AI, agent) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi: alur kerja AI, agent) dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi: alur kerja AI, agent). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: alur kerja AI — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi: alur kerja AI dalam contoh penerapan gagasan aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (aplikasi: alur kerja AI; agent)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi: alur kerja AI, agent) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi: alur kerja AI, agent) dengan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: alur kerja AI, agent), kekeliruan khas pembaca adalah tertukar antara aplikasi: alur kerja AI dan agent), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi: alur kerja AI, agent). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: alur kerja AI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: alur kerja AI dalam contoh penerapan gagasan aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: alur kerja AI, agent) sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: alur kerja AI, agent) diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: alur kerja AI, agent) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: alur kerja AI dari awal sampai akhir: rumusan soal, penerapan pakem prompt mengubah konteks; pralatih mengubah parameter pada aplikasi: alur kerja AI, agent), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: alur kerja AI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: alur kerja AI, agent) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi: alur kerja AI, agent) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi: alur kerja AI, agent) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi: alur kerja AI, agent)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem embedding kalimat untuk temu kembali berbeda dari embedding token; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: alur kerja AI, agent) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: alur kerja AI, agent) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan aplikasi: alur kerja AI, agent). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem suhu dan top-p mengubah dekoding, bukan pengetahuan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi: alur kerja AI, agent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: alur kerja AI, agent) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi: alur kerja AI, agent). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: alur kerja AI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: alur kerja AI dalam contoh penerapan gagasan aplikasi: alur kerja AI, agent)</li>
    <li>Pokok agent) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: alur kerja AI, agent) dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — suhu dan top-p mengubah dekoding, bukan pengetahuan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: alur kerja AI; agent) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi: alur kerja AI, agent), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: alur kerja AI, agent) bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: alur kerja AI, agent) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi: alur kerja AI, agent) diambil kasus yang memuat aplikasi: alur kerja AI, lalu aplikasi: alur kerja AI, agent) dikerjakan mengikuti pakem embedding kalimat untuk temu kembali berbeda dari embedding token sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: alur kerja AI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: alur kerja AI, agent) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi: alur kerja AI, agent). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi: alur kerja AI, agent)" sebagai bekal masuk; tanpa bekal itu, aplikasi: alur kerja AI, agent) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan aplikasi: alur kerja AI, agent) untuk dipakai pada bab berikutnya, "Studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi: alur kerja AI, agent) dengan pakem prompt mengubah konteks; pralatih mengubah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian prompt engineering (zero-shot, few-shot, chain-of-thought dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought; Mekanisme prompt engineering (zero-shot, few-shot, chain-of-thought langkah demi langkah; Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian prompt engineering (zero-shot, few-shot, chain-of-thought dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai prompt engineering (zero-shot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian prompt engineering (zero-shot dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (prompt engineering (zero-shot; few-shot; chain-of-thought) diurai lebih dulu, sebab kekeliruan pada studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, prompt engineering (zero-shot, few-shot, chain-of-thought meletakkan bekal bagi seluruh rangkaian studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem suhu dan top-p mengubah dekoding, bukan pengetahuan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai prompt engineering (zero-shot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata</li>
    <li>Pokok hubungan dasar prompt engineering (zero-shot pada subbab ini</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — prompt engineering (zero-shot; few-shot; chain-of-thought — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem pralatih mempelajari prediksi token berikutnya diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian prompt engineering (zero-shot, few-shot, chain-of-thought dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme prompt engineering (zero-shot, few-shot, chain-of-thought langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian prompt engineering (zero-shot, few-shot, chain-of-thought dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme prompt engineering (zero-shot, few-shot, chain-of-thought langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada prompt engineering (zero-shot, few-shot, chain-of-thought ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (prompt mengubah konteks; pralatih mengubah parameter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme prompt engineering (zero-shot, few-shot, chain-of-thought langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan prompt engineering (zero-shot dari few-shot dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme prompt engineering (zero-shot dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought langkah demi langkah pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti prompt engineering (zero-shot, few-shot, chain-of-thought sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — prompt engineering (zero-shot; few-shot; chain-of-thought — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur prompt engineering (zero-shot, few-shot, chain-of-thought diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi prompt engineering (zero-shot, few-shot, chain-of-thought pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus prompt engineering (zero-shot dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada prompt engineering (zero-shot, few-shot, chain-of-thought, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data prompt engineering (zero-shot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang prompt engineering (zero-shot, few-shot, chain-of-thought dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil prompt engineering (zero-shot, few-shot, chain-of-thought sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada prompt engineering (zero-shot, few-shot, chain-of-thought rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem prompt mengubah konteks; pralatih mengubah parameter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan prompt engineering (zero-shot dari few-shot dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung prompt engineering (zero-shot pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — prompt engineering (zero-shot; few-shot; chain-of-thought — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme prompt engineering (zero-shot, few-shot, chain-of-thought langkah demi langkah") dan subbab berikutnya ("Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme prompt engineering (zero-shot, few-shot, chain-of-thought langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil prompt engineering (zero-shot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan prompt engineering (zero-shot dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada kasus nyata pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti prompt engineering (zero-shot, few-shot, chain-of-thought sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Pembaca dikenalkan pada kosakata pokoknya — prompt engineering (zero-shot; few-shot; chain-of-thought — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur prompt engineering (zero-shot, few-shot, chain-of-thought diringkas oleh pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi prompt engineering (zero-shot, few-shot, chain-of-thought pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus prompt engineering (zero-shot dari awal sampai akhir: rumusan soal, penerapan pakem pralatih mempelajari prediksi token berikutnya pada prompt engineering (zero-shot, few-shot, chain-of-thought, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data prompt engineering (zero-shot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang prompt engineering (zero-shot, few-shot, chain-of-thought dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought") dan subbab berikutnya ("Batas keabsahan dan kegagalan model prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem suhu dan top-p mengubah dekoding, bukan pengetahuan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil prompt engineering (zero-shot, few-shot, chain-of-thought sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada prompt engineering (zero-shot, few-shot, chain-of-thought rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem prompt mengubah konteks; pralatih mengubah parameter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Batas keabsahan dan kegagalan model prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan prompt engineering (zero-shot dari few-shot dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata</li>
    <li>Pokok kegagalan model prompt engineering (zero-shot pada subbab ini</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prompt engineering (zero-shot, few-shot, chain-of-thought, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — prompt engineering (zero-shot; few-shot; chain-of-thought — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: prompt mengubah konteks; pralatih mengubah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prompt engineering (zero-shot, few-shot, chain-of-thought.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata yang memuat prompt engineering (zero-shot: diketahui dan ditanyakan ditulis lebih dulu, pakem suhu dan top-p mengubah dekoding, bukan pengetahuan diterapkan pada prompt engineering (zero-shot, few-shot, chain-of-thought baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prompt engineering (zero-shot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prompt engineering (zero-shot, few-shot, chain-of-thought, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Ruang subbab sebelumnya ("Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan prompt engineering (zero-shot, few-shot, chain-of-thought pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang prompt engineering (zero-shot, few-shot, chain-of-thought", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pralatih mempelajari prediksi token berikutnya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang prompt engineering (zero-shot, few-shot, chain-of-thought</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prompt engineering (zero-shot, few-shot, chain-of-thought secara tepat dalam rangkaian studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil prompt engineering (zero-shot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang prompt engineering (zero-shot dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata</li>
    <li>Pokok few-shot pada subbab ini</li>
    <li>Pokok chain-of-thought pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: prompt engineering (zero-shot, few-shot, chain-of-thought dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — halusinasi adalah masalah keandalan sistem, bukan sekadar model. Istilah penyusunnya — prompt engineering (zero-shot; few-shot; chain-of-thought — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada prompt engineering (zero-shot, few-shot, chain-of-thought bertumpu pada pakem kelompok ini: prompt mengubah konteks; pralatih mengubah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal prompt engineering (zero-shot, few-shot, chain-of-thought dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata diambil kasus yang memuat prompt engineering (zero-shot, lalu prompt engineering (zero-shot, few-shot, chain-of-thought dikerjakan mengikuti pakem suhu dan top-p mengubah dekoding, bukan pengetahuan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data prompt engineering (zero-shot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga prompt engineering (zero-shot, few-shot, chain-of-thought harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model prompt engineering (zero-shot, few-shot, chain-of-thought") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model prompt engineering (zero-shot, few-shot, chain-of-thought" sebagai bekal masuk; tanpa bekal itu, prompt engineering (zero-shot, few-shot, chain-of-thought kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: prompt engineering (zero-shot, few-shot, chain-of-thought pada sistem nyata dengan pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Prompt Engineering: Zero-Shot hingga CoT" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem embedding kalimat untuk temu kembali berbeda dari embedding token dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (halusinasi adalah masalah keandalan sistem, bukan sekadar model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: embedding kalimat untuk temu kembali berbeda dari embedding token. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: suhu dan top-p mengubah dekoding, bukan pengetahuan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Di sini sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem pralatih mempelajari prediksi token berikutnya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT dengan pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Model Bahasa Besar dan AI Generatif: prompt mengubah konteks; pralatih mengubah parameter. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem embedding kalimat untuk temu kembali berbeda dari embedding token diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: suhu dan top-p mengubah dekoding, bukan pengetahuan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem halusinasi adalah masalah keandalan sistem, bukan sekadar model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT dengan pakem embedding kalimat untuk temu kembali berbeda dari embedding token; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Model Bahasa Besar dan AI Generatif — prompt mengubah konteks; pralatih mengubah parameter. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: halusinasi adalah masalah keandalan sistem, bukan sekadar model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Model Bahasa Besar dan AI Generatif. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: prompt Engineering: Zero-Shot hingga CoT dengan pakem pralatih mempelajari prediksi token berikutnya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
