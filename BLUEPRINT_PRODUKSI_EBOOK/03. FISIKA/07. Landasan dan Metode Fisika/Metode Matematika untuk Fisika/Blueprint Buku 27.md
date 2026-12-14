<h1>Fungsi Green dan Metode Variasi Parameter</h1>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> Fungsi Green untuk ODE/PDE; resonansi paksa; metode variasi parameter; aplikasi di elektrodinamika. TIDAK membahas metode numerik penuh (dibahas di cabang Fisika Komputasi)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); dimensi hitung terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: simetri kontinu berpasangan besaran kekal (Noether). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat CFL membatasi langkah waktu skema eksplisit diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter. Ruang subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat CFL membatasi langkah waktu skema eksplisit diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Popper falsifikasi berhadapan paradigma Kuhn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem cabang berikut: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem velocity-Verlet menjaga energi dinamika molekular pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Bayes: posterior sebanding likelihood kali prior; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; dimensi hitung terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem Bayes: posterior sebanding likelihood kali prior diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem sistematik menggeser akurasi; acak menyebar presisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat CFL membatasi langkah waktu skema eksplisit diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: fungsi Green dan Metode Variasi Parameter untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan aplikasi di elektrodinamika". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Contoh penerapan gagasan aplikasi di elektrodinamika</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui pengertian aplikasi di elektrodinamika dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di elektrodinamika; Batas keabsahan dan kegagalan model aplikasi di elektrodinamika; Salah tafsir yang lazim mengenai aplikasi di elektrodinamika. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aplikasi di elektrodinamika sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di elektrodinamika dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di elektrodinamika. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di elektrodinamika tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di elektrodinamika dalam contoh penerapan gagasan aplikasi di elektrodinamika</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; dimensi hitung terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di elektrodinamika dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di elektrodinamika — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi di elektrodinamika, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di elektrodinamika bertumpu pada pakem cabang ini: galat Monte Carlo menyusut sebanding 1/akar N. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di elektrodinamika dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi di elektrodinamika diambil kasus yang memuat aplikasi di elektrodinamika, lalu aplikasi di elektrodinamika dikerjakan mengikuti pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di elektrodinamika dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di elektrodinamika harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi di elektrodinamika. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di elektrodinamika meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan aplikasi di elektrodinamika. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi di elektrodinamika dengan pakem Popper falsifikasi berhadapan paradigma Kuhn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di elektrodinamika. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di elektrodinamika dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan aplikasi di elektrodinamika</li>
    <li>Pokok hubungan dasar aplikasi di elektrodinamika pada subbab ini</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; kerangka kerja terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di elektrodinamika, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di elektrodinamika — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi di elektrodinamika, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di elektrodinamika.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di elektrodinamika, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi di elektrodinamika yang memuat aplikasi di elektrodinamika: diketahui dan ditanyakan ditulis lebih dulu, pakem Popper falsifikasi berhadapan paradigma Kuhn diterapkan pada aplikasi di elektrodinamika baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di elektrodinamika diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di elektrodinamika, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi di elektrodinamika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi di elektrodinamika dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di elektrodinamika dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di elektrodinamika ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di elektrodinamika. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di elektrodinamika tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan aplikasi di elektrodinamika</li>
    <li>Pokok kegagalan model aplikasi di elektrodinamika pada subbab ini</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; kerangka kerja terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di elektrodinamika dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Popper falsifikasi berhadapan paradigma Kuhn. Istilah penyusunnya — aplikasi di elektrodinamika — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi di elektrodinamika. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di elektrodinamika bertumpu pada pakem cabang ini: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di elektrodinamika dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi di elektrodinamika diambil kasus yang memuat aplikasi di elektrodinamika, lalu aplikasi di elektrodinamika dikerjakan mengikuti pakem galat Monte Carlo menyusut sebanding 1/akar N sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di elektrodinamika dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di elektrodinamika harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi di elektrodinamika. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di elektrodinamika") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi di elektrodinamika dengan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di elektrodinamika. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di elektrodinamika — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di elektrodinamika dalam contoh penerapan gagasan aplikasi di elektrodinamika</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; kerangka kerja terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di elektrodinamika, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Istilah penyusunnya — aplikasi di elektrodinamika — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi di elektrodinamika. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di elektrodinamika.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di elektrodinamika, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi di elektrodinamika yang memuat aplikasi di elektrodinamika: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 diterapkan pada aplikasi di elektrodinamika baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di elektrodinamika diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di elektrodinamika, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi di elektrodinamika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di elektrodinamika") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem galat Monte Carlo menyusut sebanding 1/akar N dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di elektrodinamika ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di elektrodinamika. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di elektrodinamika dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di elektrodinamika dalam contoh penerapan gagasan aplikasi di elektrodinamika</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dimensi hitung terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di elektrodinamika, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Istilah penyusunnya — aplikasi di elektrodinamika — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi di elektrodinamika. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di elektrodinamika.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di elektrodinamika, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi di elektrodinamika yang memuat aplikasi di elektrodinamika: diketahui dan ditanyakan ditulis lebih dulu, pakem velocity-Verlet menjaga energi dinamika molekular diterapkan pada aplikasi di elektrodinamika baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di elektrodinamika diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di elektrodinamika, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi di elektrodinamika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di elektrodinamika") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di elektrodinamika. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di elektrodinamika tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di elektrodinamika dalam contoh penerapan gagasan aplikasi di elektrodinamika</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); kerangka kerja terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di elektrodinamika dipahami mengikuti pakem cabang Landasan dan Metode Fisika — velocity-Verlet menjaga energi dinamika molekular. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di elektrodinamika — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi di elektrodinamika, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di elektrodinamika bertumpu pada pakem cabang ini: Bayes: posterior sebanding likelihood kali prior. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di elektrodinamika dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi di elektrodinamika diambil kasus yang memuat aplikasi di elektrodinamika, lalu aplikasi di elektrodinamika dikerjakan mengikuti pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di elektrodinamika dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di elektrodinamika harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi di elektrodinamika. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di elektrodinamika") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi di elektrodinamika dengan pakem Popper falsifikasi berhadapan paradigma Kuhn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di elektrodinamika. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di elektrodinamika dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di elektrodinamika dalam contoh penerapan gagasan aplikasi di elektrodinamika</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; kerangka kerja terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di elektrodinamika sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di elektrodinamika — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi di elektrodinamika, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di elektrodinamika diringkas oleh pakem cabang berikut: velocity-Verlet menjaga energi dinamika molekular. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di elektrodinamika pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di elektrodinamika dari awal sampai akhir: rumusan soal, penerapan pakem simetri kontinu berpasangan besaran kekal (Noether) pada aplikasi di elektrodinamika, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di elektrodinamika yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di elektrodinamika dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi di elektrodinamika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan aplikasi di elektrodinamika untuk dipakai pada bab berikutnya, "Mekanisme di balik fungsi Green untuk ODE/PDE". Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di elektrodinamika sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Mekanisme di balik fungsi Green untuk ODE/PDE</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE; Penerapan fungsi Green untuk ODE/PDE pada kasus nyata; Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE; Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik fungsi Green untuk ODE/PDE sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian mekanisme di balik fungsi Green untuk ODE/PDE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fungsi Green untuk ODE/PDE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik fungsi Green untuk ODE/PDE</li>
    <li>Pokok hubungan dasar fungsi Green untuk ODE/PDE pada subbab ini</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); dimensi hitung terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fungsi Green untuk ODE/PDE sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik fungsi Green untuk ODE/PDE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fungsi Green untuk ODE/PDE diringkas oleh pakem cabang berikut: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fungsi Green untuk ODE/PDE pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fungsi Green untuk ODE/PDE dari awal sampai akhir: rumusan soal, penerapan pakem velocity-Verlet menjaga energi dinamika molekular pada fungsi Green untuk ODE/PDE, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fungsi Green untuk ODE/PDE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fungsi Green untuk ODE/PDE dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik fungsi Green untuk ODE/PDE. Ruang subbab berikutnya ("Penerapan fungsi Green untuk ODE/PDE pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fungsi Green untuk ODE/PDE meletakkan bekal bagi seluruh rangkaian mekanisme di balik fungsi Green untuk ODE/PDE. Ke depan, hasilnya diteruskan ke "Penerapan fungsi Green untuk ODE/PDE pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fungsi Green untuk ODE/PDE sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fungsi Green untuk ODE/PDE rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik fungsi Green untuk ODE/PDE. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan fungsi Green untuk ODE/PDE pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian mekanisme di balik fungsi Green untuk ODE/PDE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fungsi Green untuk ODE/PDE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fungsi Green untuk ODE/PDE pada kasus nyata dalam mekanisme di balik fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; kerangka kerja terkait: Bayes: posterior sebanding likelihood kali prior</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik fungsi Green untuk ODE/PDE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem Bayes: posterior sebanding likelihood kali prior diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE") dan subbab berikutnya ("Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem simetri kontinu berpasangan besaran kekal (Noether) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fungsi Green untuk ODE/PDE ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian mekanisme di balik fungsi Green untuk ODE/PDE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fungsi Green untuk ODE/PDE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fungsi Green untuk ODE/PDE dalam mekanisme di balik fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fungsi Green untuk ODE/PDE dipahami mengikuti pakem cabang Landasan dan Metode Fisika — galat Monte Carlo menyusut sebanding 1/akar N. Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik fungsi Green untuk ODE/PDE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fungsi Green untuk ODE/PDE bertumpu pada pakem cabang ini: integral kontur = 2 pi i kali jumlah residu (Cauchy). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fungsi Green untuk ODE/PDE dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik fungsi Green untuk ODE/PDE diambil kasus yang memuat fungsi Green untuk ODE/PDE, lalu fungsi Green untuk ODE/PDE dikerjakan mengikuti pakem velocity-Verlet menjaga energi dinamika molekular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fungsi Green untuk ODE/PDE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fungsi Green untuk ODE/PDE harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan fungsi Green untuk ODE/PDE pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fungsi Green untuk ODE/PDE pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan mekanisme di balik fungsi Green untuk ODE/PDE dengan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian mekanisme di balik fungsi Green untuk ODE/PDE. Pada akhir subbab, pembaca sanggup membedakan fungsi Green untuk ODE/PDE dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik fungsi Green untuk ODE/PDE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE dalam mekanisme di balik fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fungsi Green untuk ODE/PDE dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Istilah penyusunnya — fungsi Green untuk ODE/PDE — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik fungsi Green untuk ODE/PDE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fungsi Green untuk ODE/PDE bertumpu pada pakem cabang ini: integral kontur = 2 pi i kali jumlah residu (Cauchy). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fungsi Green untuk ODE/PDE dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik fungsi Green untuk ODE/PDE diambil kasus yang memuat fungsi Green untuk ODE/PDE, lalu fungsi Green untuk ODE/PDE dikerjakan mengikuti pakem galat Monte Carlo menyusut sebanding 1/akar N sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fungsi Green untuk ODE/PDE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fungsi Green untuk ODE/PDE harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan mekanisme di balik fungsi Green untuk ODE/PDE dengan pakem syarat CFL membatasi langkah waktu skema eksplisit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fungsi Green untuk ODE/PDE, kekeliruan khas pembaca adalah tertukar antara fungsi Green untuk ODE/PDE dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian mekanisme di balik fungsi Green untuk ODE/PDE. Pada akhir subbab, pembaca sanggup membedakan fungsi Green untuk ODE/PDE dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik fungsi Green untuk ODE/PDE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fungsi Green untuk ODE/PDE dalam mekanisme di balik fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dimensi hitung terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Istilah penyusunnya — fungsi Green untuk ODE/PDE — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik fungsi Green untuk ODE/PDE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE") dan subbab berikutnya ("Sintesis sementara mengenai fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem sistematik menggeser akurasi; acak menyebar presisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian mekanisme di balik fungsi Green untuk ODE/PDE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fungsi Green untuk ODE/PDE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fungsi Green untuk ODE/PDE dalam mekanisme di balik fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; kerangka kerja terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik fungsi Green untuk ODE/PDE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem velocity-Verlet menjaga energi dinamika molekular diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik fungsi Green untuk ODE/PDE untuk dipakai pada bab berikutnya, "Bukti dan data mengenai fungsi Green untuk ODE/PDE". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem sistematik menggeser akurasi; acak menyebar presisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Bukti dan data mengenai fungsi Green untuk ODE/PDE</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini; Penerapan fungsi Green untuk ODE/PDE pada kasus nyata; Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE; Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai fungsi Green untuk ODE/PDE sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian bukti dan data mengenai fungsi Green untuk ODE/PDE. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fungsi Green untuk ODE/PDE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fungsi Green untuk ODE/PDE dalam bukti dan data mengenai fungsi Green untuk ODE/PDE</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fungsi Green untuk ODE/PDE dipahami mengikuti pakem cabang Landasan dan Metode Fisika — velocity-Verlet menjaga energi dinamika molekular. Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai fungsi Green untuk ODE/PDE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fungsi Green untuk ODE/PDE bertumpu pada pakem cabang ini: simetri kontinu berpasangan besaran kekal (Noether). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fungsi Green untuk ODE/PDE dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai fungsi Green untuk ODE/PDE diambil kasus yang memuat fungsi Green untuk ODE/PDE, lalu fungsi Green untuk ODE/PDE dikerjakan mengikuti pakem sistematik menggeser akurasi; acak menyebar presisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fungsi Green untuk ODE/PDE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fungsi Green untuk ODE/PDE harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai fungsi Green untuk ODE/PDE. Ruang subbab berikutnya ("Penerapan fungsi Green untuk ODE/PDE pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fungsi Green untuk ODE/PDE meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai fungsi Green untuk ODE/PDE. Ke depan, hasilnya diteruskan ke "Penerapan fungsi Green untuk ODE/PDE pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai fungsi Green untuk ODE/PDE dengan pakem Bayes: posterior sebanding likelihood kali prior; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan fungsi Green untuk ODE/PDE pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian bukti dan data mengenai fungsi Green untuk ODE/PDE. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fungsi Green untuk ODE/PDE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fungsi Green untuk ODE/PDE pada kasus nyata dalam bukti dan data mengenai fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dimensi hitung terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Unsur istilah yang menyusunnya (fungsi Green untuk ODE/PDE) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai fungsi Green untuk ODE/PDE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: integral kontur = 2 pi i kali jumlah residu (Cauchy). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat CFL membatasi langkah waktu skema eksplisit diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fungsi Green untuk ODE/PDE ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (integral kontur = 2 pi i kali jumlah residu (Cauchy)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian bukti dan data mengenai fungsi Green untuk ODE/PDE. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fungsi Green untuk ODE/PDE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fungsi Green untuk ODE/PDE dalam bukti dan data mengenai fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Unsur istilah yang menyusunnya (fungsi Green untuk ODE/PDE) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai fungsi Green untuk ODE/PDE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan fungsi Green untuk ODE/PDE pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fungsi Green untuk ODE/PDE pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem simetri kontinu berpasangan besaran kekal (Noether) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian bukti dan data mengenai fungsi Green untuk ODE/PDE. Pada akhir subbab, pembaca sanggup membedakan fungsi Green untuk ODE/PDE dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai fungsi Green untuk ODE/PDE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE dalam bukti dan data mengenai fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fungsi Green untuk ODE/PDE dipahami mengikuti pakem cabang Landasan dan Metode Fisika — galat Monte Carlo menyusut sebanding 1/akar N. Unsur istilah yang menyusunnya (fungsi Green untuk ODE/PDE) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai fungsi Green untuk ODE/PDE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fungsi Green untuk ODE/PDE bertumpu pada pakem cabang ini: integral kontur = 2 pi i kali jumlah residu (Cauchy). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fungsi Green untuk ODE/PDE dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai fungsi Green untuk ODE/PDE diambil kasus yang memuat fungsi Green untuk ODE/PDE, lalu fungsi Green untuk ODE/PDE dikerjakan mengikuti pakem Popper falsifikasi berhadapan paradigma Kuhn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fungsi Green untuk ODE/PDE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fungsi Green untuk ODE/PDE harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai fungsi Green untuk ODE/PDE dengan pakem velocity-Verlet menjaga energi dinamika molekular; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fungsi Green untuk ODE/PDE, kekeliruan khas pembaca adalah tertukar antara fungsi Green untuk ODE/PDE dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian bukti dan data mengenai fungsi Green untuk ODE/PDE. Pada akhir subbab, pembaca sanggup membedakan fungsi Green untuk ODE/PDE dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai fungsi Green untuk ODE/PDE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fungsi Green untuk ODE/PDE dalam bukti dan data mengenai fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Istilah penyusunnya — fungsi Green untuk ODE/PDE — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai fungsi Green untuk ODE/PDE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: syarat CFL membatasi langkah waktu skema eksplisit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai fungsi Green untuk ODE/PDE untuk dipakai pada bab berikutnya, "Studi kasus: metode variasi parameter pada sistem nyata". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Studi kasus: metode variasi parameter pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui pengertian metode variasi parameter dan kedudukannya dalam bab ini; Mekanisme metode variasi parameter langkah demi langkah; Bukti, data, dan contoh pendukung metode variasi parameter; Penerapan metode variasi parameter pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: metode variasi parameter pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian metode variasi parameter dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian studi kasus: metode variasi parameter pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode variasi parameter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian metode variasi parameter dalam studi kasus: metode variasi parameter pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode variasi parameter dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Bayes: posterior sebanding likelihood kali prior. Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: metode variasi parameter pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode variasi parameter bertumpu pada pakem cabang ini: sistematik menggeser akurasi; acak menyebar presisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode variasi parameter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: metode variasi parameter pada sistem nyata diambil kasus yang memuat metode variasi parameter, lalu metode variasi parameter dikerjakan mengikuti pakem simetri kontinu berpasangan besaran kekal (Noether) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode variasi parameter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode variasi parameter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: metode variasi parameter pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme metode variasi parameter langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode variasi parameter meletakkan bekal bagi seluruh rangkaian studi kasus: metode variasi parameter pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme metode variasi parameter langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan studi kasus: metode variasi parameter pada sistem nyata dengan pakem galat Monte Carlo menyusut sebanding 1/akar N; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme metode variasi parameter langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian studi kasus: metode variasi parameter pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode variasi parameter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metode variasi parameter langkah demi langkah dalam studi kasus: metode variasi parameter pada sistem nyata</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Unsur istilah yang menyusunnya (metode variasi parameter) diurai lebih dulu, sebab kekeliruan pada studi kasus: metode variasi parameter pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: velocity-Verlet menjaga energi dinamika molekular. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: metode variasi parameter pada sistem nyata yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem simetri kontinu berpasangan besaran kekal (Noether) diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: metode variasi parameter pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian metode variasi parameter dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian metode variasi parameter dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Popper falsifikasi berhadapan paradigma Kuhn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metode variasi parameter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (velocity-Verlet menjaga energi dinamika molekular); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian studi kasus: metode variasi parameter pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode variasi parameter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: metode variasi parameter pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metode variasi parameter pada subbab ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; kerangka kerja terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode variasi parameter sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: metode variasi parameter pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode variasi parameter diringkas oleh pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode variasi parameter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode variasi parameter dari awal sampai akhir: rumusan soal, penerapan pakem galat Monte Carlo menyusut sebanding 1/akar N pada metode variasi parameter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode variasi parameter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode variasi parameter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: metode variasi parameter pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme metode variasi parameter langkah demi langkah") dan subbab berikutnya ("Penerapan metode variasi parameter pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme metode variasi parameter langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan metode variasi parameter pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem velocity-Verlet menjaga energi dinamika molekular; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode variasi parameter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan metode variasi parameter pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian studi kasus: metode variasi parameter pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode variasi parameter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan metode variasi parameter pada kasus nyata dalam studi kasus: metode variasi parameter pada sistem nyata</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dimensi hitung terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Unsur istilah yang menyusunnya (metode variasi parameter) diurai lebih dulu, sebab kekeliruan pada studi kasus: metode variasi parameter pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: metode variasi parameter pada sistem nyata yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: metode variasi parameter pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metode variasi parameter") dan subbab berikutnya ("Salah tafsir yang lazim mengenai metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem simetri kontinu berpasangan besaran kekal (Noether) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metode variasi parameter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian studi kasus: metode variasi parameter pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode variasi parameter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai metode variasi parameter dalam studi kasus: metode variasi parameter pada sistem nyata</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode variasi parameter sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: metode variasi parameter pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode variasi parameter diringkas oleh pakem cabang berikut: integral kontur = 2 pi i kali jumlah residu (Cauchy). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode variasi parameter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode variasi parameter dari awal sampai akhir: rumusan soal, penerapan pakem velocity-Verlet menjaga energi dinamika molekular pada metode variasi parameter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode variasi parameter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode variasi parameter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: metode variasi parameter pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan metode variasi parameter pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan metode variasi parameter pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem galat Monte Carlo menyusut sebanding 1/akar N; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode variasi parameter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metode variasi parameter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: metode variasi parameter pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian studi kasus: metode variasi parameter pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan metode variasi parameter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: metode variasi parameter pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metode variasi parameter dalam studi kasus: metode variasi parameter pada sistem nyata</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); kerangka kerja terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Pembaca dikenalkan pada kosakata pokoknya — metode variasi parameter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: metode variasi parameter pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: simetri kontinu berpasangan besaran kekal (Noether). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: metode variasi parameter pada sistem nyata yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: metode variasi parameter pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: metode variasi parameter pada sistem nyata untuk dipakai pada bab berikutnya, "Keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem syarat CFL membatasi langkah waktu skema eksplisit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui pengertian aplikasi di elektrodinamika dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi di elektrodinamika; Penerapan aplikasi di elektrodinamika pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi di elektrodinamika. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di elektrodinamika dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di elektrodinamika — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di elektrodinamika dalam keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di elektrodinamika, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di elektrodinamika — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di elektrodinamika.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di elektrodinamika, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini yang memuat aplikasi di elektrodinamika: diketahui dan ditanyakan ditulis lebih dulu, pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) diterapkan pada aplikasi di elektrodinamika baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di elektrodinamika diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di elektrodinamika, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di elektrodinamika meletakkan bekal bagi seluruh rangkaian keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem simetri kontinu berpasangan besaran kekal (Noether) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi di elektrodinamika dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di elektrodinamika pada subbab ini</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; kerangka kerja terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di elektrodinamika dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Popper falsifikasi berhadapan paradigma Kuhn. Unsur istilah yang menyusunnya (aplikasi di elektrodinamika) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di elektrodinamika bertumpu pada pakem cabang ini: integral kontur = 2 pi i kali jumlah residu (Cauchy). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di elektrodinamika dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi di elektrodinamika, lalu aplikasi di elektrodinamika dikerjakan mengikuti pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di elektrodinamika dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di elektrodinamika harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian aplikasi di elektrodinamika dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi di elektrodinamika pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di elektrodinamika dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di elektrodinamika pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini dengan pakem galat Monte Carlo menyusut sebanding 1/akar N; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di elektrodinamika pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di elektrodinamika — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di elektrodinamika pada kasus nyata dalam keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); dimensi hitung terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di elektrodinamika, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di elektrodinamika — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di elektrodinamika.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di elektrodinamika, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini yang memuat aplikasi di elektrodinamika: diketahui dan ditanyakan ditulis lebih dulu, pakem Bayes: posterior sebanding likelihood kali prior diterapkan pada aplikasi di elektrodinamika baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di elektrodinamika diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di elektrodinamika, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di elektrodinamika") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di elektrodinamika ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi di elektrodinamika dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model aplikasi di elektrodinamika pada subbab ini</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di elektrodinamika, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Unsur istilah yang menyusunnya (aplikasi di elektrodinamika) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: integral kontur = 2 pi i kali jumlah residu (Cauchy). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di elektrodinamika.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di elektrodinamika, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini yang memuat aplikasi di elektrodinamika: diketahui dan ditanyakan ditulis lebih dulu, pakem velocity-Verlet menjaga energi dinamika molekular diterapkan pada aplikasi di elektrodinamika baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di elektrodinamika diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di elektrodinamika, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi di elektrodinamika pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di elektrodinamika pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem sistematik menggeser akurasi; acak menyebar presisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di elektrodinamika dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di elektrodinamika dalam keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; kerangka kerja terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di elektrodinamika sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: integral kontur = 2 pi i kali jumlah residu (Cauchy). Pembaca dikenalkan pada kosakata pokoknya — aplikasi di elektrodinamika — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di elektrodinamika diringkas oleh pakem cabang berikut: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di elektrodinamika pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di elektrodinamika dari awal sampai akhir: rumusan soal, penerapan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) pada aplikasi di elektrodinamika, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di elektrodinamika yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di elektrodinamika dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di elektrodinamika") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem syarat CFL membatasi langkah waktu skema eksplisit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di elektrodinamika sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di elektrodinamika rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di elektrodinamika tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di elektrodinamika dalam keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di elektrodinamika, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Unsur istilah yang menyusunnya (aplikasi di elektrodinamika) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di elektrodinamika.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di elektrodinamika, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini yang memuat aplikasi di elektrodinamika: diketahui dan ditanyakan ditulis lebih dulu, pakem velocity-Verlet menjaga energi dinamika molekular diterapkan pada aplikasi di elektrodinamika baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di elektrodinamika diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di elektrodinamika, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan aplikasi di elektrodinamika dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Teknik analisis terkait fungsi Green untuk ODE/PDE". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem syarat CFL membatasi langkah waktu skema eksplisit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Teknik analisis terkait fungsi Green untuk ODE/PDE</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE; Penerapan fungsi Green untuk ODE/PDE pada kasus nyata; Batas keabsahan dan kegagalan model fungsi Green untuk ODE/PDE; Salah tafsir yang lazim mengenai fungsi Green untuk ODE/PDE. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait fungsi Green untuk ODE/PDE sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian teknik analisis terkait fungsi Green untuk ODE/PDE. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fungsi Green untuk ODE/PDE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait fungsi Green untuk ODE/PDE</li>
    <li>Pokok hubungan dasar fungsi Green untuk ODE/PDE pada subbab ini</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; kerangka kerja terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Istilah penyusunnya — fungsi Green untuk ODE/PDE — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait fungsi Green untuk ODE/PDE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: syarat CFL membatasi langkah waktu skema eksplisit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait fungsi Green untuk ODE/PDE. Ruang subbab berikutnya ("Penerapan fungsi Green untuk ODE/PDE pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fungsi Green untuk ODE/PDE meletakkan bekal bagi seluruh rangkaian teknik analisis terkait fungsi Green untuk ODE/PDE. Ke depan, hasilnya diteruskan ke "Penerapan fungsi Green untuk ODE/PDE pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Bayes: posterior sebanding likelihood kali prior dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fungsi Green untuk ODE/PDE ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (syarat CFL membatasi langkah waktu skema eksplisit); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan fungsi Green untuk ODE/PDE pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian teknik analisis terkait fungsi Green untuk ODE/PDE. Pada akhir subbab, pembaca sanggup membedakan fungsi Green untuk ODE/PDE dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait fungsi Green untuk ODE/PDE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fungsi Green untuk ODE/PDE pada kasus nyata dalam teknik analisis terkait fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fungsi Green untuk ODE/PDE dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Istilah penyusunnya — fungsi Green untuk ODE/PDE — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait fungsi Green untuk ODE/PDE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fungsi Green untuk ODE/PDE bertumpu pada pakem cabang ini: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fungsi Green untuk ODE/PDE dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait fungsi Green untuk ODE/PDE diambil kasus yang memuat fungsi Green untuk ODE/PDE, lalu fungsi Green untuk ODE/PDE dikerjakan mengikuti pakem sistematik menggeser akurasi; acak menyebar presisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fungsi Green untuk ODE/PDE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fungsi Green untuk ODE/PDE harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE") dan subbab berikutnya ("Batas keabsahan dan kegagalan model fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait fungsi Green untuk ODE/PDE dengan pakem velocity-Verlet menjaga energi dinamika molekular; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fungsi Green untuk ODE/PDE, kekeliruan khas pembaca adalah tertukar antara fungsi Green untuk ODE/PDE dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian teknik analisis terkait fungsi Green untuk ODE/PDE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fungsi Green untuk ODE/PDE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait fungsi Green untuk ODE/PDE</li>
    <li>Pokok kegagalan model fungsi Green untuk ODE/PDE pada subbab ini</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; kerangka kerja terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fungsi Green untuk ODE/PDE sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Unsur istilah yang menyusunnya (fungsi Green untuk ODE/PDE) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait fungsi Green untuk ODE/PDE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fungsi Green untuk ODE/PDE diringkas oleh pakem cabang berikut: simetri kontinu berpasangan besaran kekal (Noether). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fungsi Green untuk ODE/PDE pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fungsi Green untuk ODE/PDE dari awal sampai akhir: rumusan soal, penerapan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) pada fungsi Green untuk ODE/PDE, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fungsi Green untuk ODE/PDE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fungsi Green untuk ODE/PDE dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan fungsi Green untuk ODE/PDE pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fungsi Green untuk ODE/PDE pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fungsi Green untuk ODE/PDE sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian teknik analisis terkait fungsi Green untuk ODE/PDE. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fungsi Green untuk ODE/PDE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fungsi Green untuk ODE/PDE dalam teknik analisis terkait fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; kerangka kerja terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Istilah penyusunnya — fungsi Green untuk ODE/PDE — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait fungsi Green untuk ODE/PDE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fungsi Green untuk ODE/PDE") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fungsi Green untuk ODE/PDE ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian teknik analisis terkait fungsi Green untuk ODE/PDE. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fungsi Green untuk ODE/PDE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE dalam teknik analisis terkait fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; kerangka kerja terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Istilah penyusunnya — fungsi Green untuk ODE/PDE — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait fungsi Green untuk ODE/PDE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem Bayes: posterior sebanding likelihood kali prior diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai fungsi Green untuk ODE/PDE") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian teknik analisis terkait fungsi Green untuk ODE/PDE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fungsi Green untuk ODE/PDE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE dalam teknik analisis terkait fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; dimensi hitung terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Unsur istilah yang menyusunnya (fungsi Green untuk ODE/PDE) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait fungsi Green untuk ODE/PDE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: simetri kontinu berpasangan besaran kekal (Noether). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem Bayes: posterior sebanding likelihood kali prior diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait fungsi Green untuk ODE/PDE untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami metode variasi parameter". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem sistematik menggeser akurasi; acak menyebar presisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fungsi Green untuk ODE/PDE ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (simetri kontinu berpasangan besaran kekal (Noether)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Perbandingan pendekatan dalam memahami metode variasi parameter</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui pengertian metode variasi parameter dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar metode variasi parameter; Mekanisme metode variasi parameter langkah demi langkah; Penerapan metode variasi parameter pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami metode variasi parameter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian metode variasi parameter dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metode variasi parameter. Pada akhir subbab, pembaca sanggup membedakan metode variasi parameter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami metode variasi parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian metode variasi parameter dalam perbandingan pendekatan dalam memahami metode variasi parameter</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; kerangka kerja terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode variasi parameter dipahami mengikuti pakem cabang Landasan dan Metode Fisika — integral kontur = 2 pi i kali jumlah residu (Cauchy). Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami metode variasi parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode variasi parameter bertumpu pada pakem cabang ini: Bayes: posterior sebanding likelihood kali prior. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode variasi parameter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami metode variasi parameter diambil kasus yang memuat metode variasi parameter, lalu metode variasi parameter dikerjakan mengikuti pakem simetri kontinu berpasangan besaran kekal (Noether) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode variasi parameter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode variasi parameter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami metode variasi parameter. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode variasi parameter meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami metode variasi parameter. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami metode variasi parameter dengan pakem galat Monte Carlo menyusut sebanding 1/akar N; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metode variasi parameter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode variasi parameter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami metode variasi parameter</li>
    <li>Pokok hubungan dasar metode variasi parameter pada subbab ini</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami metode variasi parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami metode variasi parameter yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem galat Monte Carlo menyusut sebanding 1/akar N diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami metode variasi parameter. Ruang subbab sebelumnya ("Pengertian metode variasi parameter dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme metode variasi parameter langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian metode variasi parameter dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme metode variasi parameter langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem velocity-Verlet menjaga energi dinamika molekular dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metode variasi parameter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme metode variasi parameter langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metode variasi parameter. Pada akhir subbab, pembaca sanggup membedakan metode variasi parameter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami metode variasi parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metode variasi parameter langkah demi langkah dalam perbandingan pendekatan dalam memahami metode variasi parameter</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; dimensi hitung terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode variasi parameter dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Pembaca dikenalkan pada kosakata pokoknya — metode variasi parameter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami metode variasi parameter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode variasi parameter bertumpu pada pakem cabang ini: sistematik menggeser akurasi; acak menyebar presisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode variasi parameter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami metode variasi parameter diambil kasus yang memuat metode variasi parameter, lalu metode variasi parameter dikerjakan mengikuti pakem Bayes: posterior sebanding likelihood kali prior sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode variasi parameter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode variasi parameter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metode variasi parameter") dan subbab berikutnya ("Penerapan metode variasi parameter pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan metode variasi parameter pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami metode variasi parameter dengan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metode variasi parameter, kekeliruan khas pembaca adalah tertukar antara metode variasi parameter dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan metode variasi parameter pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metode variasi parameter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode variasi parameter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan metode variasi parameter pada kasus nyata dalam perbandingan pendekatan dalam memahami metode variasi parameter</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; dimensi hitung terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami metode variasi parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami metode variasi parameter yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat CFL membatasi langkah waktu skema eksplisit diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami metode variasi parameter. Ruang subbab sebelumnya ("Mekanisme metode variasi parameter langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme metode variasi parameter langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metode variasi parameter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Popper falsifikasi berhadapan paradigma Kuhn); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metode variasi parameter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode variasi parameter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metode variasi parameter dalam perbandingan pendekatan dalam memahami metode variasi parameter</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; dimensi hitung terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode variasi parameter sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Popper falsifikasi berhadapan paradigma Kuhn. Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami metode variasi parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode variasi parameter diringkas oleh pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode variasi parameter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode variasi parameter dari awal sampai akhir: rumusan soal, penerapan pakem syarat CFL membatasi langkah waktu skema eksplisit pada metode variasi parameter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode variasi parameter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode variasi parameter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan metode variasi parameter pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan metode variasi parameter pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem simetri kontinu berpasangan besaran kekal (Noether); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode variasi parameter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian perbandingan pendekatan dalam memahami metode variasi parameter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode variasi parameter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metode variasi parameter dalam perbandingan pendekatan dalam memahami metode variasi parameter</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode variasi parameter dipahami mengikuti pakem cabang Landasan dan Metode Fisika — galat Monte Carlo menyusut sebanding 1/akar N. Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami metode variasi parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode variasi parameter bertumpu pada pakem cabang ini: velocity-Verlet menjaga energi dinamika molekular. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode variasi parameter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami metode variasi parameter diambil kasus yang memuat metode variasi parameter, lalu metode variasi parameter dikerjakan mengikuti pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode variasi parameter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode variasi parameter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami metode variasi parameter. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami metode variasi parameter untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada aplikasi di elektrodinamika". Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami metode variasi parameter dengan pakem Bayes: posterior sebanding likelihood kali prior; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Besaran dan hubungan kunci pada aplikasi di elektrodinamika</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi di elektrodinamika; Penerapan aplikasi di elektrodinamika pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi di elektrodinamika; Salah tafsir yang lazim mengenai aplikasi di elektrodinamika. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi di elektrodinamika sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di elektrodinamika. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di elektrodinamika tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada aplikasi di elektrodinamika</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di elektrodinamika pada subbab ini</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di elektrodinamika sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Pembaca dikenalkan pada kosakata pokoknya — aplikasi di elektrodinamika — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi di elektrodinamika, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di elektrodinamika diringkas oleh pakem cabang berikut: velocity-Verlet menjaga energi dinamika molekular. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di elektrodinamika pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di elektrodinamika dari awal sampai akhir: rumusan soal, penerapan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) pada aplikasi di elektrodinamika, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di elektrodinamika yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di elektrodinamika dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi di elektrodinamika. Ruang subbab berikutnya ("Penerapan aplikasi di elektrodinamika pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di elektrodinamika meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada aplikasi di elektrodinamika. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di elektrodinamika pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di elektrodinamika sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi di elektrodinamika pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di elektrodinamika. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di elektrodinamika dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di elektrodinamika pada kasus nyata dalam besaran dan hubungan kunci pada aplikasi di elektrodinamika</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di elektrodinamika dipahami mengikuti pakem cabang Landasan dan Metode Fisika — simetri kontinu berpasangan besaran kekal (Noether). Pembaca dikenalkan pada kosakata pokoknya — aplikasi di elektrodinamika — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi di elektrodinamika, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di elektrodinamika bertumpu pada pakem cabang ini: syarat CFL membatasi langkah waktu skema eksplisit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di elektrodinamika dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi di elektrodinamika diambil kasus yang memuat aplikasi di elektrodinamika, lalu aplikasi di elektrodinamika dikerjakan mengikuti pakem Bayes: posterior sebanding likelihood kali prior sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di elektrodinamika dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di elektrodinamika harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi di elektrodinamika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di elektrodinamika") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi di elektrodinamika dengan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di elektrodinamika, kekeliruan khas pembaca adalah tertukar antara aplikasi di elektrodinamika dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di elektrodinamika. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di elektrodinamika dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada aplikasi di elektrodinamika</li>
    <li>Pokok kegagalan model aplikasi di elektrodinamika pada subbab ini</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di elektrodinamika, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Unsur istilah yang menyusunnya (aplikasi di elektrodinamika) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi di elektrodinamika umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bayes: posterior sebanding likelihood kali prior. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di elektrodinamika.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di elektrodinamika, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi di elektrodinamika yang memuat aplikasi di elektrodinamika: diketahui dan ditanyakan ditulis lebih dulu, pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) diterapkan pada aplikasi di elektrodinamika baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di elektrodinamika diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di elektrodinamika, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi di elektrodinamika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi di elektrodinamika pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di elektrodinamika pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem syarat CFL membatasi langkah waktu skema eksplisit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di elektrodinamika. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di elektrodinamika dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di elektrodinamika dalam besaran dan hubungan kunci pada aplikasi di elektrodinamika</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; kerangka kerja terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di elektrodinamika sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Pembaca dikenalkan pada kosakata pokoknya — aplikasi di elektrodinamika — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi di elektrodinamika, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di elektrodinamika diringkas oleh pakem cabang berikut: velocity-Verlet menjaga energi dinamika molekular. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di elektrodinamika pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di elektrodinamika dari awal sampai akhir: rumusan soal, penerapan pakem Bayes: posterior sebanding likelihood kali prior pada aplikasi di elektrodinamika, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di elektrodinamika yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di elektrodinamika dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi di elektrodinamika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di elektrodinamika") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Popper falsifikasi berhadapan paradigma Kuhn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di elektrodinamika sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di elektrodinamika rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada aplikasi di elektrodinamika. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem velocity-Verlet menjaga energi dinamika molekular, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di elektrodinamika. Pada akhir subbab, pembaca sanggup membedakan aplikasi di elektrodinamika dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi di elektrodinamika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di elektrodinamika dalam besaran dan hubungan kunci pada aplikasi di elektrodinamika</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di elektrodinamika sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Istilah penyusunnya — aplikasi di elektrodinamika — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi di elektrodinamika. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di elektrodinamika diringkas oleh pakem cabang berikut: Bayes: posterior sebanding likelihood kali prior. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di elektrodinamika pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di elektrodinamika dari awal sampai akhir: rumusan soal, penerapan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 pada aplikasi di elektrodinamika, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di elektrodinamika yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di elektrodinamika dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi di elektrodinamika. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di elektrodinamika") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem integral kontur = 2 pi i kali jumlah residu (Cauchy); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di elektrodinamika sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di elektrodinamika. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di elektrodinamika — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di elektrodinamika dalam besaran dan hubungan kunci pada aplikasi di elektrodinamika</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di elektrodinamika dipahami mengikuti pakem cabang Landasan dan Metode Fisika — simetri kontinu berpasangan besaran kekal (Noether). Unsur istilah yang menyusunnya (aplikasi di elektrodinamika) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi di elektrodinamika umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di elektrodinamika bertumpu pada pakem cabang ini: integral kontur = 2 pi i kali jumlah residu (Cauchy). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di elektrodinamika dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi di elektrodinamika diambil kasus yang memuat aplikasi di elektrodinamika, lalu aplikasi di elektrodinamika dikerjakan mengikuti pakem syarat CFL membatasi langkah waktu skema eksplisit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di elektrodinamika dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di elektrodinamika harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi di elektrodinamika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di elektrodinamika") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi di elektrodinamika dengan pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di elektrodinamika, kekeliruan khas pembaca adalah tertukar antara aplikasi di elektrodinamika dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi di elektrodinamika. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di elektrodinamika tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di elektrodinamika dalam besaran dan hubungan kunci pada aplikasi di elektrodinamika</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di elektrodinamika, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Unsur istilah yang menyusunnya (aplikasi di elektrodinamika) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi di elektrodinamika umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bayes: posterior sebanding likelihood kali prior. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di elektrodinamika.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di elektrodinamika, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi di elektrodinamika yang memuat aplikasi di elektrodinamika: diketahui dan ditanyakan ditulis lebih dulu, pakem sistematik menggeser akurasi; acak menyebar presisi diterapkan pada aplikasi di elektrodinamika baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di elektrodinamika diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di elektrodinamika, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi di elektrodinamika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada aplikasi di elektrodinamika untuk dipakai pada bab berikutnya, "Teknik analisis terkait resonansi paksa". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Popper falsifikasi berhadapan paradigma Kuhn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Teknik analisis terkait resonansi paksa</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui besaran penentu dan hubungan dasar resonansi paksa; Mekanisme resonansi paksa langkah demi langkah; Bukti, data, dan contoh pendukung resonansi paksa; Batas keabsahan dan kegagalan model resonansi paksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait resonansi paksa sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar resonansi paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian teknik analisis terkait resonansi paksa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resonansi paksa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait resonansi paksa</li>
    <li>Pokok hubungan dasar resonansi paksa pada subbab ini</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resonansi paksa sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Unsur istilah yang menyusunnya (resonansi paksa) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait resonansi paksa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resonansi paksa diringkas oleh pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resonansi paksa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resonansi paksa dari awal sampai akhir: rumusan soal, penerapan pakem velocity-Verlet menjaga energi dinamika molekular pada resonansi paksa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resonansi paksa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resonansi paksa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait resonansi paksa. Ruang subbab berikutnya ("Mekanisme resonansi paksa langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, resonansi paksa meletakkan bekal bagi seluruh rangkaian teknik analisis terkait resonansi paksa. Ke depan, hasilnya diteruskan ke "Mekanisme resonansi paksa langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resonansi paksa sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada resonansi paksa rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait resonansi paksa. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistematik menggeser akurasi; acak menyebar presisi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme resonansi paksa langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian teknik analisis terkait resonansi paksa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resonansi paksa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme resonansi paksa langkah demi langkah dalam teknik analisis terkait resonansi paksa</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonansi paksa dipahami mengikuti pakem cabang Landasan dan Metode Fisika — simetri kontinu berpasangan besaran kekal (Noether). Unsur istilah yang menyusunnya (resonansi paksa) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait resonansi paksa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonansi paksa bertumpu pada pakem cabang ini: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonansi paksa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait resonansi paksa diambil kasus yang memuat resonansi paksa, lalu resonansi paksa dikerjakan mengikuti pakem galat Monte Carlo menyusut sebanding 1/akar N sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonansi paksa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonansi paksa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait resonansi paksa. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar resonansi paksa") dan subbab berikutnya ("Bukti, data, dan contoh pendukung resonansi paksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar resonansi paksa" sebagai bekal masuk; tanpa bekal itu, resonansi paksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung resonansi paksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait resonansi paksa dengan pakem velocity-Verlet menjaga energi dinamika molekular; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resonansi paksa, kekeliruan khas pembaca adalah tertukar antara resonansi paksa dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung resonansi paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian teknik analisis terkait resonansi paksa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resonansi paksa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait resonansi paksa</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung resonansi paksa pada subbab ini</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resonansi paksa sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Istilah penyusunnya — resonansi paksa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait resonansi paksa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resonansi paksa diringkas oleh pakem cabang berikut: simetri kontinu berpasangan besaran kekal (Noether). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resonansi paksa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resonansi paksa dari awal sampai akhir: rumusan soal, penerapan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) pada resonansi paksa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resonansi paksa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resonansi paksa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait resonansi paksa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme resonansi paksa langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model resonansi paksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme resonansi paksa langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, resonansi paksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model resonansi paksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Bayes: posterior sebanding likelihood kali prior; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resonansi paksa sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model resonansi paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian teknik analisis terkait resonansi paksa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resonansi paksa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait resonansi paksa</li>
    <li>Pokok kegagalan model resonansi paksa pada subbab ini</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonansi paksa, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Pembaca dikenalkan pada kosakata pokoknya — resonansi paksa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait resonansi paksa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bayes: posterior sebanding likelihood kali prior. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonansi paksa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonansi paksa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait resonansi paksa yang memuat resonansi paksa: diketahui dan ditanyakan ditulis lebih dulu, pakem galat Monte Carlo menyusut sebanding 1/akar N diterapkan pada resonansi paksa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonansi paksa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonansi paksa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait resonansi paksa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung resonansi paksa") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan resonansi paksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung resonansi paksa" sebagai bekal masuk; tanpa bekal itu, resonansi paksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan resonansi paksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem velocity-Verlet menjaga energi dinamika molekular dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan resonansi paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian teknik analisis terkait resonansi paksa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resonansi paksa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan resonansi paksa dalam teknik analisis terkait resonansi paksa</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; dimensi hitung terkait: Bayes: posterior sebanding likelihood kali prior</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonansi paksa dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Pembaca dikenalkan pada kosakata pokoknya — resonansi paksa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait resonansi paksa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonansi paksa bertumpu pada pakem cabang ini: sistematik menggeser akurasi; acak menyebar presisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonansi paksa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait resonansi paksa diambil kasus yang memuat resonansi paksa, lalu resonansi paksa dikerjakan mengikuti pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonansi paksa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonansi paksa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait resonansi paksa. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model resonansi paksa") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam resonansi paksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model resonansi paksa" sebagai bekal masuk; tanpa bekal itu, resonansi paksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam resonansi paksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait resonansi paksa dengan pakem galat Monte Carlo menyusut sebanding 1/akar N; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resonansi paksa, kekeliruan khas pembaca adalah tertukar antara resonansi paksa dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam resonansi paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian teknik analisis terkait resonansi paksa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resonansi paksa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam resonansi paksa dalam teknik analisis terkait resonansi paksa</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonansi paksa, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Istilah penyusunnya — resonansi paksa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait resonansi paksa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonansi paksa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonansi paksa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait resonansi paksa yang memuat resonansi paksa: diketahui dan ditanyakan ditulis lebih dulu, pakem simetri kontinu berpasangan besaran kekal (Noether) diterapkan pada resonansi paksa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonansi paksa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonansi paksa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait resonansi paksa. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan resonansi paksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan resonansi paksa" sebagai bekal masuk; tanpa bekal itu, resonansi paksa kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait resonansi paksa untuk dipakai pada bab berikutnya, "Mekanisme di balik resonansi paksa". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem sistematik menggeser akurasi; acak menyebar presisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Mekanisme di balik resonansi paksa</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui pengertian resonansi paksa dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung resonansi paksa; Batas keabsahan dan kegagalan model resonansi paksa; Pertanyaan terbuka terkait resonansi paksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik resonansi paksa sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian resonansi paksa dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian mekanisme di balik resonansi paksa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resonansi paksa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian resonansi paksa dalam mekanisme di balik resonansi paksa</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonansi paksa dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Popper falsifikasi berhadapan paradigma Kuhn. Istilah penyusunnya — resonansi paksa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik resonansi paksa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonansi paksa bertumpu pada pakem cabang ini: syarat CFL membatasi langkah waktu skema eksplisit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonansi paksa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik resonansi paksa diambil kasus yang memuat resonansi paksa, lalu resonansi paksa dikerjakan mengikuti pakem simetri kontinu berpasangan besaran kekal (Noether) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonansi paksa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonansi paksa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik resonansi paksa. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung resonansi paksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, resonansi paksa meletakkan bekal bagi seluruh rangkaian mekanisme di balik resonansi paksa. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung resonansi paksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan mekanisme di balik resonansi paksa dengan pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung resonansi paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian mekanisme di balik resonansi paksa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resonansi paksa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik resonansi paksa</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung resonansi paksa pada subbab ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonansi paksa dipahami mengikuti pakem cabang Landasan dan Metode Fisika — velocity-Verlet menjaga energi dinamika molekular. Unsur istilah yang menyusunnya (resonansi paksa) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik resonansi paksa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonansi paksa bertumpu pada pakem cabang ini: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonansi paksa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik resonansi paksa diambil kasus yang memuat resonansi paksa, lalu resonansi paksa dikerjakan mengikuti pakem sistematik menggeser akurasi; acak menyebar presisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonansi paksa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonansi paksa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik resonansi paksa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian resonansi paksa dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model resonansi paksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian resonansi paksa dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, resonansi paksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model resonansi paksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan mekanisme di balik resonansi paksa dengan pakem syarat CFL membatasi langkah waktu skema eksplisit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model resonansi paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian mekanisme di balik resonansi paksa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resonansi paksa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik resonansi paksa</li>
    <li>Pokok kegagalan model resonansi paksa pada subbab ini</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; kerangka kerja terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonansi paksa, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Unsur istilah yang menyusunnya (resonansi paksa) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik resonansi paksa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: syarat CFL membatasi langkah waktu skema eksplisit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonansi paksa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonansi paksa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik resonansi paksa yang memuat resonansi paksa: diketahui dan ditanyakan ditulis lebih dulu, pakem velocity-Verlet menjaga energi dinamika molekular diterapkan pada resonansi paksa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonansi paksa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonansi paksa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik resonansi paksa. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung resonansi paksa") dan subbab berikutnya ("Pertanyaan terbuka terkait resonansi paksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung resonansi paksa" sebagai bekal masuk; tanpa bekal itu, resonansi paksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait resonansi paksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait resonansi paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian mekanisme di balik resonansi paksa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resonansi paksa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait resonansi paksa dalam mekanisme di balik resonansi paksa</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonansi paksa dipahami mengikuti pakem cabang Landasan dan Metode Fisika — syarat CFL membatasi langkah waktu skema eksplisit. Pembaca dikenalkan pada kosakata pokoknya — resonansi paksa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik resonansi paksa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonansi paksa bertumpu pada pakem cabang ini: Popper falsifikasi berhadapan paradigma Kuhn. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonansi paksa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik resonansi paksa diambil kasus yang memuat resonansi paksa, lalu resonansi paksa dikerjakan mengikuti pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonansi paksa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonansi paksa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik resonansi paksa. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model resonansi paksa") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam resonansi paksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model resonansi paksa" sebagai bekal masuk; tanpa bekal itu, resonansi paksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam resonansi paksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan mekanisme di balik resonansi paksa dengan pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam resonansi paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian mekanisme di balik resonansi paksa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resonansi paksa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam resonansi paksa dalam mekanisme di balik resonansi paksa</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resonansi paksa sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Istilah penyusunnya — resonansi paksa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik resonansi paksa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resonansi paksa diringkas oleh pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resonansi paksa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resonansi paksa dari awal sampai akhir: rumusan soal, penerapan pakem simetri kontinu berpasangan besaran kekal (Noether) pada resonansi paksa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resonansi paksa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resonansi paksa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik resonansi paksa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait resonansi paksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait resonansi paksa" sebagai bekal masuk; tanpa bekal itu, resonansi paksa kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik resonansi paksa untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan metode variasi parameter". Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem integral kontur = 2 pi i kali jumlah residu (Cauchy); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resonansi paksa sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Contoh penerapan gagasan metode variasi parameter</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui besaran penentu dan hubungan dasar metode variasi parameter; Salah tafsir yang lazim mengenai metode variasi parameter; Pertanyaan terbuka terkait metode variasi parameter; Teknik pengukuran yang terkait dengan metode variasi parameter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan metode variasi parameter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian contoh penerapan gagasan metode variasi parameter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode variasi parameter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan metode variasi parameter</li>
    <li>Pokok hubungan dasar metode variasi parameter pada subbab ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; kerangka kerja terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode variasi parameter sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Unsur istilah yang menyusunnya (metode variasi parameter) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan metode variasi parameter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode variasi parameter diringkas oleh pakem cabang berikut: Bayes: posterior sebanding likelihood kali prior. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode variasi parameter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode variasi parameter dari awal sampai akhir: rumusan soal, penerapan pakem galat Monte Carlo menyusut sebanding 1/akar N pada metode variasi parameter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode variasi parameter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode variasi parameter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan metode variasi parameter. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode variasi parameter meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan metode variasi parameter. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode variasi parameter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metode variasi parameter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan metode variasi parameter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Bayes: posterior sebanding likelihood kali prior, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian contoh penerapan gagasan metode variasi parameter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode variasi parameter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai metode variasi parameter dalam contoh penerapan gagasan metode variasi parameter</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan metode variasi parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan metode variasi parameter yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem Bayes: posterior sebanding likelihood kali prior diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metode variasi parameter") dan subbab berikutnya ("Pertanyaan terbuka terkait metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem velocity-Verlet menjaga energi dinamika molekular dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metode variasi parameter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian contoh penerapan gagasan metode variasi parameter. Pada akhir subbab, pembaca sanggup membedakan metode variasi parameter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan metode variasi parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metode variasi parameter dalam contoh penerapan gagasan metode variasi parameter</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; kerangka kerja terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Popper falsifikasi berhadapan paradigma Kuhn. Pembaca dikenalkan pada kosakata pokoknya — metode variasi parameter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan metode variasi parameter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan metode variasi parameter yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem sistematik menggeser akurasi; acak menyebar presisi diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai metode variasi parameter") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem syarat CFL membatasi langkah waktu skema eksplisit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian contoh penerapan gagasan metode variasi parameter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode variasi parameter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metode variasi parameter dalam contoh penerapan gagasan metode variasi parameter</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode variasi parameter dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan metode variasi parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode variasi parameter bertumpu pada pakem cabang ini: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode variasi parameter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan metode variasi parameter diambil kasus yang memuat metode variasi parameter, lalu metode variasi parameter dikerjakan mengikuti pakem galat Monte Carlo menyusut sebanding 1/akar N sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode variasi parameter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode variasi parameter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metode variasi parameter") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan metode variasi parameter dengan pakem Bayes: posterior sebanding likelihood kali prior; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metode variasi parameter, kekeliruan khas pembaca adalah tertukar antara metode variasi parameter dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian contoh penerapan gagasan metode variasi parameter. Pada akhir subbab, pembaca sanggup membedakan metode variasi parameter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan metode variasi parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metode variasi parameter dalam contoh penerapan gagasan metode variasi parameter</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; kerangka kerja terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Unsur istilah yang menyusunnya (metode variasi parameter) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan metode variasi parameter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: syarat CFL membatasi langkah waktu skema eksplisit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan metode variasi parameter yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem Popper falsifikasi berhadapan paradigma Kuhn diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan metode variasi parameter. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan metode variasi parameter untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem sistematik menggeser akurasi; acak menyebar presisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE; Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah; Salah tafsir yang lazim mengenai fungsi Green untuk ODE/PDE. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fungsi Green untuk ODE/PDE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fungsi Green untuk ODE/PDE dalam perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: Bayes: posterior sebanding likelihood kali prior</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Istilah penyusunnya — fungsi Green untuk ODE/PDE — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fungsi Green untuk ODE/PDE meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem simetri kontinu berpasangan besaran kekal (Noether) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fungsi Green untuk ODE/PDE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE</li>
    <li>Pokok hubungan dasar fungsi Green untuk ODE/PDE pada subbab ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fungsi Green untuk ODE/PDE dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fungsi Green untuk ODE/PDE bertumpu pada pakem cabang ini: velocity-Verlet menjaga energi dinamika molekular. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fungsi Green untuk ODE/PDE dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE diambil kasus yang memuat fungsi Green untuk ODE/PDE, lalu fungsi Green untuk ODE/PDE dikerjakan mengikuti pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fungsi Green untuk ODE/PDE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fungsi Green untuk ODE/PDE harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE dengan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fungsi Green untuk ODE/PDE, kekeliruan khas pembaca adalah tertukar antara fungsi Green untuk ODE/PDE dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fungsi Green untuk ODE/PDE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme fungsi Green untuk ODE/PDE langkah demi langkah dalam perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; kerangka kerja terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fungsi Green untuk ODE/PDE dipahami mengikuti pakem cabang Landasan dan Metode Fisika — integral kontur = 2 pi i kali jumlah residu (Cauchy). Istilah penyusunnya — fungsi Green untuk ODE/PDE — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fungsi Green untuk ODE/PDE bertumpu pada pakem cabang ini: simetri kontinu berpasangan besaran kekal (Noether). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fungsi Green untuk ODE/PDE dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE diambil kasus yang memuat fungsi Green untuk ODE/PDE, lalu fungsi Green untuk ODE/PDE dikerjakan mengikuti pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fungsi Green untuk ODE/PDE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fungsi Green untuk ODE/PDE harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE") dan subbab berikutnya ("Salah tafsir yang lazim mengenai fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE dengan pakem Popper falsifikasi berhadapan paradigma Kuhn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fungsi Green untuk ODE/PDE, kekeliruan khas pembaca adalah tertukar antara fungsi Green untuk ODE/PDE dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fungsi Green untuk ODE/PDE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fungsi Green untuk ODE/PDE dalam perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); dimensi hitung terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fungsi Green untuk ODE/PDE sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Unsur istilah yang menyusunnya (fungsi Green untuk ODE/PDE) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fungsi Green untuk ODE/PDE diringkas oleh pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fungsi Green untuk ODE/PDE pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fungsi Green untuk ODE/PDE dari awal sampai akhir: rumusan soal, penerapan pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 pada fungsi Green untuk ODE/PDE, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fungsi Green untuk ODE/PDE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fungsi Green untuk ODE/PDE dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem integral kontur = 2 pi i kali jumlah residu (Cauchy); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fungsi Green untuk ODE/PDE sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fungsi Green untuk ODE/PDE rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem galat Monte Carlo menyusut sebanding 1/akar N, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fungsi Green untuk ODE/PDE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fungsi Green untuk ODE/PDE dalam perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: velocity-Verlet menjaga energi dinamika molekular. Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai fungsi Green untuk ODE/PDE") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem syarat CFL membatasi langkah waktu skema eksplisit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fungsi Green untuk ODE/PDE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE dalam perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; kerangka kerja terkait: Bayes: posterior sebanding likelihood kali prior</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fungsi Green untuk ODE/PDE sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Unsur istilah yang menyusunnya (fungsi Green untuk ODE/PDE) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fungsi Green untuk ODE/PDE diringkas oleh pakem cabang berikut: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fungsi Green untuk ODE/PDE pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fungsi Green untuk ODE/PDE dari awal sampai akhir: rumusan soal, penerapan pakem simetri kontinu berpasangan besaran kekal (Noether) pada fungsi Green untuk ODE/PDE, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fungsi Green untuk ODE/PDE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fungsi Green untuk ODE/PDE dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami fungsi Green untuk ODE/PDE untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang metode variasi parameter". Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem sistematik menggeser akurasi; acak menyebar presisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fungsi Green untuk ODE/PDE sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Sejarah perkembangan pemahaman tentang metode variasi parameter</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui pengertian metode variasi parameter dan kedudukannya dalam bab ini; Penerapan metode variasi parameter pada kasus nyata; Batas keabsahan dan kegagalan model metode variasi parameter; Pertanyaan terbuka terkait metode variasi parameter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang metode variasi parameter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian metode variasi parameter dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang metode variasi parameter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode variasi parameter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian metode variasi parameter dalam sejarah perkembangan pemahaman tentang metode variasi parameter</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: galat Monte Carlo menyusut sebanding 1/akar N. Unsur istilah yang menyusunnya (metode variasi parameter) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang metode variasi parameter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang metode variasi parameter yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat CFL membatasi langkah waktu skema eksplisit diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang metode variasi parameter. Ruang subbab berikutnya ("Penerapan metode variasi parameter pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode variasi parameter meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang metode variasi parameter. Ke depan, hasilnya diteruskan ke "Penerapan metode variasi parameter pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem simetri kontinu berpasangan besaran kekal (Noether) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan metode variasi parameter pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang metode variasi parameter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode variasi parameter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan metode variasi parameter pada kasus nyata dalam sejarah perkembangan pemahaman tentang metode variasi parameter</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: velocity-Verlet menjaga energi dinamika molekular. Pembaca dikenalkan pada kosakata pokoknya — metode variasi parameter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang metode variasi parameter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang metode variasi parameter yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian metode variasi parameter dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian metode variasi parameter dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metode variasi parameter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang metode variasi parameter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode variasi parameter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang metode variasi parameter</li>
    <li>Pokok kegagalan model metode variasi parameter pada subbab ini</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Unsur istilah yang menyusunnya (metode variasi parameter) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang metode variasi parameter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang metode variasi parameter yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem velocity-Verlet menjaga energi dinamika molekular diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan metode variasi parameter pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan metode variasi parameter pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Popper falsifikasi berhadapan paradigma Kuhn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang metode variasi parameter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode variasi parameter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metode variasi parameter dalam sejarah perkembangan pemahaman tentang metode variasi parameter</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Unsur istilah yang menyusunnya (metode variasi parameter) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang metode variasi parameter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: integral kontur = 2 pi i kali jumlah residu (Cauchy). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang metode variasi parameter yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem Bayes: posterior sebanding likelihood kali prior diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang metode variasi parameter. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metode variasi parameter") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem sistematik menggeser akurasi; acak menyebar presisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang metode variasi parameter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode variasi parameter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metode variasi parameter dalam sejarah perkembangan pemahaman tentang metode variasi parameter</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; kerangka kerja terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode variasi parameter sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang metode variasi parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode variasi parameter diringkas oleh pakem cabang berikut: velocity-Verlet menjaga energi dinamika molekular. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode variasi parameter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode variasi parameter dari awal sampai akhir: rumusan soal, penerapan pakem sistematik menggeser akurasi; acak menyebar presisi pada metode variasi parameter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode variasi parameter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode variasi parameter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang metode variasi parameter. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metode variasi parameter") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem simetri kontinu berpasangan besaran kekal (Noether); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode variasi parameter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang metode variasi parameter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode variasi parameter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metode variasi parameter dalam sejarah perkembangan pemahaman tentang metode variasi parameter</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; dimensi hitung terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode variasi parameter sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang metode variasi parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode variasi parameter diringkas oleh pakem cabang berikut: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode variasi parameter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode variasi parameter dari awal sampai akhir: rumusan soal, penerapan pakem velocity-Verlet menjaga energi dinamika molekular pada metode variasi parameter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode variasi parameter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode variasi parameter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang metode variasi parameter. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metode variasi parameter") dan subbab berikutnya ("Sintesis sementara mengenai metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem galat Monte Carlo menyusut sebanding 1/akar N; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode variasi parameter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang metode variasi parameter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode variasi parameter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metode variasi parameter dalam sejarah perkembangan pemahaman tentang metode variasi parameter</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); dimensi hitung terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode variasi parameter dipahami mengikuti pakem cabang Landasan dan Metode Fisika — galat Monte Carlo menyusut sebanding 1/akar N. Unsur istilah yang menyusunnya (metode variasi parameter) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang metode variasi parameter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode variasi parameter bertumpu pada pakem cabang ini: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode variasi parameter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang metode variasi parameter diambil kasus yang memuat metode variasi parameter, lalu metode variasi parameter dikerjakan mengikuti pakem velocity-Verlet menjaga energi dinamika molekular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode variasi parameter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode variasi parameter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang metode variasi parameter. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang metode variasi parameter untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi di elektrodinamika". Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang metode variasi parameter dengan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Model teoretis untuk aplikasi di elektrodinamika</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di elektrodinamika; Mekanisme aplikasi di elektrodinamika langkah demi langkah; Salah tafsir yang lazim mengenai aplikasi di elektrodinamika; Pertanyaan terbuka terkait aplikasi di elektrodinamika. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi di elektrodinamika sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian model teoretis untuk aplikasi di elektrodinamika. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di elektrodinamika dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk aplikasi di elektrodinamika</li>
    <li>Pokok hubungan dasar aplikasi di elektrodinamika pada subbab ini</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; kerangka kerja terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di elektrodinamika, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di elektrodinamika — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di elektrodinamika, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di elektrodinamika.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di elektrodinamika, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di elektrodinamika yang memuat aplikasi di elektrodinamika: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat CFL membatasi langkah waktu skema eksplisit diterapkan pada aplikasi di elektrodinamika baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di elektrodinamika diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di elektrodinamika, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di elektrodinamika. Ruang subbab berikutnya ("Mekanisme aplikasi di elektrodinamika langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di elektrodinamika meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi di elektrodinamika. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di elektrodinamika langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem velocity-Verlet menjaga energi dinamika molekular dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di elektrodinamika ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat Monte Carlo menyusut sebanding 1/akar N); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di elektrodinamika langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian model teoretis untuk aplikasi di elektrodinamika. Pada akhir subbab, pembaca sanggup membedakan aplikasi di elektrodinamika dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di elektrodinamika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di elektrodinamika langkah demi langkah dalam model teoretis untuk aplikasi di elektrodinamika</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di elektrodinamika, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Unsur istilah yang menyusunnya (aplikasi di elektrodinamika) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di elektrodinamika umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di elektrodinamika.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di elektrodinamika, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di elektrodinamika yang memuat aplikasi di elektrodinamika: diketahui dan ditanyakan ditulis lebih dulu, pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 diterapkan pada aplikasi di elektrodinamika baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di elektrodinamika diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di elektrodinamika, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di elektrodinamika. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di elektrodinamika") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem galat Monte Carlo menyusut sebanding 1/akar N dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di elektrodinamika ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistematik menggeser akurasi; acak menyebar presisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian model teoretis untuk aplikasi di elektrodinamika. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di elektrodinamika dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di elektrodinamika dalam model teoretis untuk aplikasi di elektrodinamika</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; kerangka kerja terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di elektrodinamika sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Unsur istilah yang menyusunnya (aplikasi di elektrodinamika) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di elektrodinamika umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di elektrodinamika diringkas oleh pakem cabang berikut: velocity-Verlet menjaga energi dinamika molekular. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di elektrodinamika pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di elektrodinamika dari awal sampai akhir: rumusan soal, penerapan pakem Popper falsifikasi berhadapan paradigma Kuhn pada aplikasi di elektrodinamika, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di elektrodinamika yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di elektrodinamika dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di elektrodinamika. Ruang subbab sebelumnya ("Mekanisme aplikasi di elektrodinamika langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di elektrodinamika langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Bayes: posterior sebanding likelihood kali prior; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di elektrodinamika sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di elektrodinamika rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi di elektrodinamika. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem velocity-Verlet menjaga energi dinamika molekular, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian model teoretis untuk aplikasi di elektrodinamika. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di elektrodinamika — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di elektrodinamika dalam model teoretis untuk aplikasi di elektrodinamika</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di elektrodinamika dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Unsur istilah yang menyusunnya (aplikasi di elektrodinamika) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di elektrodinamika umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di elektrodinamika bertumpu pada pakem cabang ini: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di elektrodinamika dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di elektrodinamika diambil kasus yang memuat aplikasi di elektrodinamika, lalu aplikasi di elektrodinamika dikerjakan mengikuti pakem Popper falsifikasi berhadapan paradigma Kuhn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di elektrodinamika dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di elektrodinamika harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di elektrodinamika. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di elektrodinamika") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di elektrodinamika dengan pakem syarat CFL membatasi langkah waktu skema eksplisit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian model teoretis untuk aplikasi di elektrodinamika. Pada akhir subbab, pembaca sanggup membedakan aplikasi di elektrodinamika dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di elektrodinamika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di elektrodinamika dalam model teoretis untuk aplikasi di elektrodinamika</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; kerangka kerja terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di elektrodinamika, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Istilah penyusunnya — aplikasi di elektrodinamika — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi di elektrodinamika. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di elektrodinamika.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di elektrodinamika, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di elektrodinamika yang memuat aplikasi di elektrodinamika: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 diterapkan pada aplikasi di elektrodinamika baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di elektrodinamika diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di elektrodinamika, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di elektrodinamika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi di elektrodinamika untuk dipakai pada bab berikutnya, "Mekanisme di balik metode variasi parameter". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem velocity-Verlet menjaga energi dinamika molekular dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Mekanisme di balik metode variasi parameter</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui batas keabsahan dan kegagalan model metode variasi parameter; Salah tafsir yang lazim mengenai metode variasi parameter; Pertanyaan terbuka terkait metode variasi parameter; Sejarah singkat pemahaman tentang metode variasi parameter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik metode variasi parameter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian mekanisme di balik metode variasi parameter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode variasi parameter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik metode variasi parameter</li>
    <li>Pokok kegagalan model metode variasi parameter pada subbab ini</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; kerangka kerja terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik metode variasi parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik metode variasi parameter yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode variasi parameter meletakkan bekal bagi seluruh rangkaian mekanisme di balik metode variasi parameter. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian mekanisme di balik metode variasi parameter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode variasi parameter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai metode variasi parameter dalam mekanisme di balik metode variasi parameter</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Unsur istilah yang menyusunnya (metode variasi parameter) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik metode variasi parameter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bayes: posterior sebanding likelihood kali prior. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik metode variasi parameter yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik metode variasi parameter. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metode variasi parameter") dan subbab berikutnya ("Pertanyaan terbuka terkait metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem galat Monte Carlo menyusut sebanding 1/akar N dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metode variasi parameter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bayes: posterior sebanding likelihood kali prior); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian mekanisme di balik metode variasi parameter. Pada akhir subbab, pembaca sanggup membedakan metode variasi parameter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik metode variasi parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metode variasi parameter dalam mekanisme di balik metode variasi parameter</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; kerangka kerja terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Unsur istilah yang menyusunnya (metode variasi parameter) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik metode variasi parameter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: syarat CFL membatasi langkah waktu skema eksplisit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik metode variasi parameter yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai metode variasi parameter") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian mekanisme di balik metode variasi parameter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode variasi parameter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metode variasi parameter dalam mekanisme di balik metode variasi parameter</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode variasi parameter sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Pembaca dikenalkan pada kosakata pokoknya — metode variasi parameter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik metode variasi parameter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode variasi parameter diringkas oleh pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode variasi parameter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode variasi parameter dari awal sampai akhir: rumusan soal, penerapan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 pada metode variasi parameter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode variasi parameter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode variasi parameter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metode variasi parameter. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metode variasi parameter") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Popper falsifikasi berhadapan paradigma Kuhn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode variasi parameter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian mekanisme di balik metode variasi parameter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode variasi parameter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metode variasi parameter dalam mekanisme di balik metode variasi parameter</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dimensi hitung terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode variasi parameter dipahami mengikuti pakem cabang Landasan dan Metode Fisika — velocity-Verlet menjaga energi dinamika molekular. Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik metode variasi parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode variasi parameter bertumpu pada pakem cabang ini: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode variasi parameter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik metode variasi parameter diambil kasus yang memuat metode variasi parameter, lalu metode variasi parameter dikerjakan mengikuti pakem Popper falsifikasi berhadapan paradigma Kuhn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode variasi parameter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode variasi parameter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metode variasi parameter. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metode variasi parameter") dan subbab berikutnya ("Sintesis sementara mengenai metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan mekanisme di balik metode variasi parameter dengan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metode variasi parameter, kekeliruan khas pembaca adalah tertukar antara metode variasi parameter dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian mekanisme di balik metode variasi parameter. Pada akhir subbab, pembaca sanggup membedakan metode variasi parameter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik metode variasi parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metode variasi parameter dalam mekanisme di balik metode variasi parameter</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode variasi parameter sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: integral kontur = 2 pi i kali jumlah residu (Cauchy). Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik metode variasi parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode variasi parameter diringkas oleh pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode variasi parameter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode variasi parameter dari awal sampai akhir: rumusan soal, penerapan pakem velocity-Verlet menjaga energi dinamika molekular pada metode variasi parameter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode variasi parameter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode variasi parameter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik metode variasi parameter untuk dipakai pada bab berikutnya, "Metode variasi parameter". Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem simetri kontinu berpasangan besaran kekal (Noether); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode variasi parameter sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Metode variasi parameter</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui besaran penentu dan hubungan dasar metode variasi parameter; Bukti, data, dan contoh pendukung metode variasi parameter; Batas keabsahan dan kegagalan model metode variasi parameter; Salah tafsir yang lazim mengenai metode variasi parameter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan metode variasi parameter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian metode variasi parameter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode variasi parameter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam metode variasi parameter</li>
    <li>Pokok hubungan dasar metode variasi parameter pada subbab ini</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; kerangka kerja terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: integral kontur = 2 pi i kali jumlah residu (Cauchy). Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam metode variasi parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang metode variasi parameter yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam metode variasi parameter. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode variasi parameter meletakkan bekal bagi seluruh rangkaian metode variasi parameter. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem simetri kontinu berpasangan besaran kekal (Noether) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metode variasi parameter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistematik menggeser akurasi; acak menyebar presisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian metode variasi parameter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode variasi parameter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam metode variasi parameter</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metode variasi parameter pada subbab ini</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; kerangka kerja terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode variasi parameter sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Pembaca dikenalkan pada kosakata pokoknya — metode variasi parameter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di metode variasi parameter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode variasi parameter diringkas oleh pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode variasi parameter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode variasi parameter dari awal sampai akhir: rumusan soal, penerapan pakem sistematik menggeser akurasi; acak menyebar presisi pada metode variasi parameter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode variasi parameter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode variasi parameter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metode variasi parameter") dan subbab berikutnya ("Batas keabsahan dan kegagalan model metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem galat Monte Carlo menyusut sebanding 1/akar N; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode variasi parameter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian metode variasi parameter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode variasi parameter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam metode variasi parameter</li>
    <li>Pokok kegagalan model metode variasi parameter pada subbab ini</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); dimensi hitung terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode variasi parameter sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Unsur istilah yang menyusunnya (metode variasi parameter) diurai lebih dulu, sebab kekeliruan pada metode variasi parameter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode variasi parameter diringkas oleh pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode variasi parameter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode variasi parameter dari awal sampai akhir: rumusan soal, penerapan pakem Bayes: posterior sebanding likelihood kali prior pada metode variasi parameter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode variasi parameter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode variasi parameter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metode variasi parameter") dan subbab berikutnya ("Salah tafsir yang lazim mengenai metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem syarat CFL membatasi langkah waktu skema eksplisit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode variasi parameter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian metode variasi parameter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode variasi parameter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai metode variasi parameter dalam metode variasi parameter</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; dimensi hitung terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode variasi parameter sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Istilah penyusunnya — metode variasi parameter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam metode variasi parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode variasi parameter diringkas oleh pakem cabang berikut: simetri kontinu berpasangan besaran kekal (Noether). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode variasi parameter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode variasi parameter dari awal sampai akhir: rumusan soal, penerapan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) pada metode variasi parameter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode variasi parameter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode variasi parameter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam metode variasi parameter. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metode variasi parameter") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem sistematik menggeser akurasi; acak menyebar presisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode variasi parameter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metode variasi parameter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam metode variasi parameter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem simetri kontinu berpasangan besaran kekal (Noether), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian metode variasi parameter. Pada akhir subbab, pembaca sanggup membedakan metode variasi parameter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam metode variasi parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metode variasi parameter dalam metode variasi parameter</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode variasi parameter dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Popper falsifikasi berhadapan paradigma Kuhn. Unsur istilah yang menyusunnya (metode variasi parameter) diurai lebih dulu, sebab kekeliruan pada metode variasi parameter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode variasi parameter bertumpu pada pakem cabang ini: galat Monte Carlo menyusut sebanding 1/akar N. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode variasi parameter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi metode variasi parameter diambil kasus yang memuat metode variasi parameter, lalu metode variasi parameter dikerjakan mengikuti pakem velocity-Verlet menjaga energi dinamika molekular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode variasi parameter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode variasi parameter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam metode variasi parameter. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai metode variasi parameter") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan metode variasi parameter dengan pakem syarat CFL membatasi langkah waktu skema eksplisit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian metode variasi parameter. Pada akhir subbab, pembaca sanggup membedakan metode variasi parameter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam metode variasi parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metode variasi parameter dalam metode variasi parameter</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode variasi parameter dipahami mengikuti pakem cabang Landasan dan Metode Fisika — syarat CFL membatasi langkah waktu skema eksplisit. Pembaca dikenalkan pada kosakata pokoknya — metode variasi parameter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di metode variasi parameter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode variasi parameter bertumpu pada pakem cabang ini: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode variasi parameter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi metode variasi parameter diambil kasus yang memuat metode variasi parameter, lalu metode variasi parameter dikerjakan mengikuti pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode variasi parameter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode variasi parameter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal metode variasi parameter untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE". Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan metode variasi parameter dengan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE; Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah; Penerapan fungsi Green untuk ODE/PDE pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fungsi Green untuk ODE/PDE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fungsi Green untuk ODE/PDE dalam salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dimensi hitung terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fungsi Green untuk ODE/PDE sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: integral kontur = 2 pi i kali jumlah residu (Cauchy). Istilah penyusunnya — fungsi Green untuk ODE/PDE — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fungsi Green untuk ODE/PDE diringkas oleh pakem cabang berikut: velocity-Verlet menjaga energi dinamika molekular. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fungsi Green untuk ODE/PDE pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fungsi Green untuk ODE/PDE dari awal sampai akhir: rumusan soal, penerapan pakem syarat CFL membatasi langkah waktu skema eksplisit pada fungsi Green untuk ODE/PDE, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fungsi Green untuk ODE/PDE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fungsi Green untuk ODE/PDE dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fungsi Green untuk ODE/PDE meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fungsi Green untuk ODE/PDE sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fungsi Green untuk ODE/PDE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE</li>
    <li>Pokok hubungan dasar fungsi Green untuk ODE/PDE pada subbab ini</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fungsi Green untuk ODE/PDE dipahami mengikuti pakem cabang Landasan dan Metode Fisika — velocity-Verlet menjaga energi dinamika molekular. Istilah penyusunnya — fungsi Green untuk ODE/PDE — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fungsi Green untuk ODE/PDE bertumpu pada pakem cabang ini: integral kontur = 2 pi i kali jumlah residu (Cauchy). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fungsi Green untuk ODE/PDE dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE diambil kasus yang memuat fungsi Green untuk ODE/PDE, lalu fungsi Green untuk ODE/PDE dikerjakan mengikuti pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fungsi Green untuk ODE/PDE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fungsi Green untuk ODE/PDE harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE dengan pakem Bayes: posterior sebanding likelihood kali prior; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fungsi Green untuk ODE/PDE, kekeliruan khas pembaca adalah tertukar antara fungsi Green untuk ODE/PDE dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fungsi Green untuk ODE/PDE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme fungsi Green untuk ODE/PDE langkah demi langkah dalam salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); dimensi hitung terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fungsi Green untuk ODE/PDE sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fungsi Green untuk ODE/PDE diringkas oleh pakem cabang berikut: syarat CFL membatasi langkah waktu skema eksplisit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fungsi Green untuk ODE/PDE pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fungsi Green untuk ODE/PDE dari awal sampai akhir: rumusan soal, penerapan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) pada fungsi Green untuk ODE/PDE, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fungsi Green untuk ODE/PDE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fungsi Green untuk ODE/PDE dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE") dan subbab berikutnya ("Penerapan fungsi Green untuk ODE/PDE pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan fungsi Green untuk ODE/PDE pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem sistematik menggeser akurasi; acak menyebar presisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fungsi Green untuk ODE/PDE sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fungsi Green untuk ODE/PDE rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem syarat CFL membatasi langkah waktu skema eksplisit, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan fungsi Green untuk ODE/PDE pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fungsi Green untuk ODE/PDE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fungsi Green untuk ODE/PDE pada kasus nyata dalam salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); kerangka kerja terkait: Bayes: posterior sebanding likelihood kali prior</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fungsi Green untuk ODE/PDE dipahami mengikuti pakem cabang Landasan dan Metode Fisika — peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Unsur istilah yang menyusunnya (fungsi Green untuk ODE/PDE) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fungsi Green untuk ODE/PDE bertumpu pada pakem cabang ini: simetri kontinu berpasangan besaran kekal (Noether). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fungsi Green untuk ODE/PDE dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE diambil kasus yang memuat fungsi Green untuk ODE/PDE, lalu fungsi Green untuk ODE/PDE dikerjakan mengikuti pakem sistematik menggeser akurasi; acak menyebar presisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fungsi Green untuk ODE/PDE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fungsi Green untuk ODE/PDE harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE dengan pakem galat Monte Carlo menyusut sebanding 1/akar N; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fungsi Green untuk ODE/PDE, kekeliruan khas pembaca adalah tertukar antara fungsi Green untuk ODE/PDE dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fungsi Green untuk ODE/PDE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fungsi Green untuk ODE/PDE dalam salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; kerangka kerja terkait: Bayes: posterior sebanding likelihood kali prior</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fungsi Green untuk ODE/PDE sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fungsi Green untuk ODE/PDE diringkas oleh pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fungsi Green untuk ODE/PDE pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fungsi Green untuk ODE/PDE dari awal sampai akhir: rumusan soal, penerapan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) pada fungsi Green untuk ODE/PDE, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fungsi Green untuk ODE/PDE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fungsi Green untuk ODE/PDE dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Penerapan fungsi Green untuk ODE/PDE pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fungsi Green untuk ODE/PDE pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem syarat CFL membatasi langkah waktu skema eksplisit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fungsi Green untuk ODE/PDE sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fungsi Green untuk ODE/PDE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE dalam salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; dimensi hitung terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fungsi Green untuk ODE/PDE dipahami mengikuti pakem cabang Landasan dan Metode Fisika — peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fungsi Green untuk ODE/PDE bertumpu pada pakem cabang ini: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fungsi Green untuk ODE/PDE dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE diambil kasus yang memuat fungsi Green untuk ODE/PDE, lalu fungsi Green untuk ODE/PDE dikerjakan mengikuti pakem syarat CFL membatasi langkah waktu skema eksplisit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fungsi Green untuk ODE/PDE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fungsi Green untuk ODE/PDE harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE dengan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fungsi Green untuk ODE/PDE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE dalam salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dimensi hitung terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem Bayes: posterior sebanding likelihood kali prior diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang fungsi Green untuk ODE/PDE untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan resonansi paksa". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fungsi Green untuk ODE/PDE ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat Monte Carlo menyusut sebanding 1/akar N); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Contoh penerapan gagasan resonansi paksa</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui pengertian resonansi paksa dan kedudukannya dalam bab ini; Penerapan resonansi paksa pada kasus nyata; Batas keabsahan dan kegagalan model resonansi paksa; Pertanyaan terbuka terkait resonansi paksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan resonansi paksa sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian resonansi paksa dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian contoh penerapan gagasan resonansi paksa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resonansi paksa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian resonansi paksa dalam contoh penerapan gagasan resonansi paksa</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonansi paksa dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Unsur istilah yang menyusunnya (resonansi paksa) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan resonansi paksa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonansi paksa bertumpu pada pakem cabang ini: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonansi paksa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan resonansi paksa diambil kasus yang memuat resonansi paksa, lalu resonansi paksa dikerjakan mengikuti pakem galat Monte Carlo menyusut sebanding 1/akar N sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonansi paksa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonansi paksa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan resonansi paksa dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan resonansi paksa pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, resonansi paksa meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan resonansi paksa. Ke depan, hasilnya diteruskan ke "Penerapan resonansi paksa pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan resonansi paksa dengan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan resonansi paksa pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian contoh penerapan gagasan resonansi paksa. Pada akhir subbab, pembaca sanggup membedakan resonansi paksa dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan resonansi paksa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan resonansi paksa pada kasus nyata dalam contoh penerapan gagasan resonansi paksa</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonansi paksa, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Unsur istilah yang menyusunnya (resonansi paksa) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan resonansi paksa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonansi paksa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonansi paksa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan resonansi paksa yang memuat resonansi paksa: diketahui dan ditanyakan ditulis lebih dulu, pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) diterapkan pada resonansi paksa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonansi paksa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonansi paksa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan resonansi paksa. Ruang subbab sebelumnya ("Pengertian resonansi paksa dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model resonansi paksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian resonansi paksa dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, resonansi paksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model resonansi paksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem syarat CFL membatasi langkah waktu skema eksplisit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada resonansi paksa ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Popper falsifikasi berhadapan paradigma Kuhn); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model resonansi paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian contoh penerapan gagasan resonansi paksa. Pada akhir subbab, pembaca sanggup membedakan resonansi paksa dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan resonansi paksa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan resonansi paksa</li>
    <li>Pokok kegagalan model resonansi paksa pada subbab ini</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonansi paksa, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: velocity-Verlet menjaga energi dinamika molekular. Istilah penyusunnya — resonansi paksa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan resonansi paksa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonansi paksa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonansi paksa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan resonansi paksa yang memuat resonansi paksa: diketahui dan ditanyakan ditulis lebih dulu, pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 diterapkan pada resonansi paksa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonansi paksa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonansi paksa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan resonansi paksa. Ruang subbab sebelumnya ("Penerapan resonansi paksa pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait resonansi paksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan resonansi paksa pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, resonansi paksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait resonansi paksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait resonansi paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian contoh penerapan gagasan resonansi paksa. Pada akhir subbab, pembaca sanggup membedakan resonansi paksa dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan resonansi paksa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait resonansi paksa dalam contoh penerapan gagasan resonansi paksa</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); kerangka kerja terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonansi paksa, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Unsur istilah yang menyusunnya (resonansi paksa) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan resonansi paksa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonansi paksa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonansi paksa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan resonansi paksa yang memuat resonansi paksa: diketahui dan ditanyakan ditulis lebih dulu, pakem simetri kontinu berpasangan besaran kekal (Noether) diterapkan pada resonansi paksa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonansi paksa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonansi paksa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan resonansi paksa. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model resonansi paksa") dan subbab berikutnya ("Sejarah singkat pemahaman tentang resonansi paksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model resonansi paksa" sebagai bekal masuk; tanpa bekal itu, resonansi paksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang resonansi paksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem sistematik menggeser akurasi; acak menyebar presisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang resonansi paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian contoh penerapan gagasan resonansi paksa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resonansi paksa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang resonansi paksa dalam contoh penerapan gagasan resonansi paksa</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; kerangka kerja terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonansi paksa, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Pembaca dikenalkan pada kosakata pokoknya — resonansi paksa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan resonansi paksa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonansi paksa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonansi paksa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan resonansi paksa yang memuat resonansi paksa: diketahui dan ditanyakan ditulis lebih dulu, pakem galat Monte Carlo menyusut sebanding 1/akar N diterapkan pada resonansi paksa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonansi paksa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonansi paksa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan resonansi paksa. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait resonansi paksa") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan resonansi paksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait resonansi paksa" sebagai bekal masuk; tanpa bekal itu, resonansi paksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan resonansi paksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan resonansi paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonansi paksa secara tepat dalam rangkaian contoh penerapan gagasan resonansi paksa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resonansi paksa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan resonansi paksa dalam contoh penerapan gagasan resonansi paksa</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; dimensi hitung terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonansi paksa dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Pembaca dikenalkan pada kosakata pokoknya — resonansi paksa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan resonansi paksa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonansi paksa bertumpu pada pakem cabang ini: sistematik menggeser akurasi; acak menyebar presisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonansi paksa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan resonansi paksa diambil kasus yang memuat resonansi paksa, lalu resonansi paksa dikerjakan mengikuti pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonansi paksa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonansi paksa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan resonansi paksa. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang resonansi paksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang resonansi paksa" sebagai bekal masuk; tanpa bekal itu, resonansi paksa kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan resonansi paksa untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang fungsi Green untuk ODE/PDE". Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan resonansi paksa dengan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resonansi paksa, kekeliruan khas pembaca adalah tertukar antara resonansi paksa dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Batas keabsahan uraian tentang fungsi Green untuk ODE/PDE</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini; Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah; Bukti, data, dan contoh pendukung fungsi Green untuk ODE/PDE; Batas keabsahan dan kegagalan model fungsi Green untuk ODE/PDE. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang fungsi Green untuk ODE/PDE sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian batas keabsahan uraian tentang fungsi Green untuk ODE/PDE. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fungsi Green untuk ODE/PDE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fungsi Green untuk ODE/PDE dalam batas keabsahan uraian tentang fungsi Green untuk ODE/PDE</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Popper falsifikasi berhadapan paradigma Kuhn. Unsur istilah yang menyusunnya (fungsi Green untuk ODE/PDE) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang fungsi Green untuk ODE/PDE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat CFL membatasi langkah waktu skema eksplisit diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fungsi Green untuk ODE/PDE meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang fungsi Green untuk ODE/PDE. Ke depan, hasilnya diteruskan ke "Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem velocity-Verlet menjaga energi dinamika molekular dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian batas keabsahan uraian tentang fungsi Green untuk ODE/PDE. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fungsi Green untuk ODE/PDE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme fungsi Green untuk ODE/PDE langkah demi langkah dalam batas keabsahan uraian tentang fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; dimensi hitung terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fungsi Green untuk ODE/PDE sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Istilah penyusunnya — fungsi Green untuk ODE/PDE — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang fungsi Green untuk ODE/PDE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fungsi Green untuk ODE/PDE diringkas oleh pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fungsi Green untuk ODE/PDE pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fungsi Green untuk ODE/PDE dari awal sampai akhir: rumusan soal, penerapan pakem Popper falsifikasi berhadapan paradigma Kuhn pada fungsi Green untuk ODE/PDE, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fungsi Green untuk ODE/PDE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fungsi Green untuk ODE/PDE dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem velocity-Verlet menjaga energi dinamika molekular; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fungsi Green untuk ODE/PDE sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fungsi Green untuk ODE/PDE rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang fungsi Green untuk ODE/PDE. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian batas keabsahan uraian tentang fungsi Green untuk ODE/PDE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fungsi Green untuk ODE/PDE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang fungsi Green untuk ODE/PDE</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung fungsi Green untuk ODE/PDE pada subbab ini</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Istilah penyusunnya — fungsi Green untuk ODE/PDE — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang fungsi Green untuk ODE/PDE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme fungsi Green untuk ODE/PDE langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian batas keabsahan uraian tentang fungsi Green untuk ODE/PDE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fungsi Green untuk ODE/PDE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang fungsi Green untuk ODE/PDE</li>
    <li>Pokok kegagalan model fungsi Green untuk ODE/PDE pada subbab ini</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; kerangka kerja terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fungsi Green untuk ODE/PDE dipahami mengikuti pakem cabang Landasan dan Metode Fisika — integral kontur = 2 pi i kali jumlah residu (Cauchy). Unsur istilah yang menyusunnya (fungsi Green untuk ODE/PDE) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang fungsi Green untuk ODE/PDE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fungsi Green untuk ODE/PDE bertumpu pada pakem cabang ini: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fungsi Green untuk ODE/PDE dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang fungsi Green untuk ODE/PDE diambil kasus yang memuat fungsi Green untuk ODE/PDE, lalu fungsi Green untuk ODE/PDE dikerjakan mengikuti pakem galat Monte Carlo menyusut sebanding 1/akar N sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fungsi Green untuk ODE/PDE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fungsi Green untuk ODE/PDE harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung fungsi Green untuk ODE/PDE") dan subbab berikutnya ("Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang fungsi Green untuk ODE/PDE dengan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian batas keabsahan uraian tentang fungsi Green untuk ODE/PDE. Pada akhir subbab, pembaca sanggup membedakan fungsi Green untuk ODE/PDE dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang fungsi Green untuk ODE/PDE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fungsi Green untuk ODE/PDE dalam batas keabsahan uraian tentang fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dimensi hitung terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fungsi Green untuk ODE/PDE sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Unsur istilah yang menyusunnya (fungsi Green untuk ODE/PDE) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang fungsi Green untuk ODE/PDE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fungsi Green untuk ODE/PDE diringkas oleh pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fungsi Green untuk ODE/PDE pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fungsi Green untuk ODE/PDE dari awal sampai akhir: rumusan soal, penerapan pakem syarat CFL membatasi langkah waktu skema eksplisit pada fungsi Green untuk ODE/PDE, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fungsi Green untuk ODE/PDE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fungsi Green untuk ODE/PDE dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang fungsi Green untuk ODE/PDE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fungsi Green untuk ODE/PDE") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem simetri kontinu berpasangan besaran kekal (Noether); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fungsi Green untuk ODE/PDE sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian batas keabsahan uraian tentang fungsi Green untuk ODE/PDE. Pada akhir subbab, pembaca sanggup membedakan fungsi Green untuk ODE/PDE dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang fungsi Green untuk ODE/PDE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE dalam batas keabsahan uraian tentang fungsi Green untuk ODE/PDE</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); kerangka kerja terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang fungsi Green untuk ODE/PDE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang fungsi Green untuk ODE/PDE yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem simetri kontinu berpasangan besaran kekal (Noether) diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang fungsi Green untuk ODE/PDE. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang fungsi Green untuk ODE/PDE untuk dipakai pada bab berikutnya, "Keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung fungsi Green untuk ODE/PDE; Penerapan fungsi Green untuk ODE/PDE pada kasus nyata; Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fungsi Green untuk ODE/PDE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fungsi Green untuk ODE/PDE dalam keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fungsi Green untuk ODE/PDE sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fungsi Green untuk ODE/PDE diringkas oleh pakem cabang berikut: syarat CFL membatasi langkah waktu skema eksplisit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fungsi Green untuk ODE/PDE pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fungsi Green untuk ODE/PDE dari awal sampai akhir: rumusan soal, penerapan pakem Bayes: posterior sebanding likelihood kali prior pada fungsi Green untuk ODE/PDE, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fungsi Green untuk ODE/PDE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fungsi Green untuk ODE/PDE dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fungsi Green untuk ODE/PDE meletakkan bekal bagi seluruh rangkaian keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fungsi Green untuk ODE/PDE sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fungsi Green untuk ODE/PDE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung fungsi Green untuk ODE/PDE pada subbab ini</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fungsi Green untuk ODE/PDE dipahami mengikuti pakem cabang Landasan dan Metode Fisika — integral kontur = 2 pi i kali jumlah residu (Cauchy). Unsur istilah yang menyusunnya (fungsi Green untuk ODE/PDE) diurai lebih dulu, sebab kekeliruan pada keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fungsi Green untuk ODE/PDE bertumpu pada pakem cabang ini: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fungsi Green untuk ODE/PDE dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini diambil kasus yang memuat fungsi Green untuk ODE/PDE, lalu fungsi Green untuk ODE/PDE dikerjakan mengikuti pakem Popper falsifikasi berhadapan paradigma Kuhn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fungsi Green untuk ODE/PDE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fungsi Green untuk ODE/PDE harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan fungsi Green untuk ODE/PDE pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fungsi Green untuk ODE/PDE dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan fungsi Green untuk ODE/PDE pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini dengan pakem sistematik menggeser akurasi; acak menyebar presisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan fungsi Green untuk ODE/PDE pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fungsi Green untuk ODE/PDE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fungsi Green untuk ODE/PDE pada kasus nyata dalam keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: galat Monte Carlo menyusut sebanding 1/akar N. Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem Bayes: posterior sebanding likelihood kali prior diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung fungsi Green untuk ODE/PDE") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem syarat CFL membatasi langkah waktu skema eksplisit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fungsi Green untuk ODE/PDE ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Popper falsifikasi berhadapan paradigma Kuhn); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fungsi Green untuk ODE/PDE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE dalam keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; kerangka kerja terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fungsi Green untuk ODE/PDE dipahami mengikuti pakem cabang Landasan dan Metode Fisika — sistematik menggeser akurasi; acak menyebar presisi. Istilah penyusunnya — fungsi Green untuk ODE/PDE — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fungsi Green untuk ODE/PDE bertumpu pada pakem cabang ini: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fungsi Green untuk ODE/PDE dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini diambil kasus yang memuat fungsi Green untuk ODE/PDE, lalu fungsi Green untuk ODE/PDE dikerjakan mengikuti pakem velocity-Verlet menjaga energi dinamika molekular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fungsi Green untuk ODE/PDE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fungsi Green untuk ODE/PDE harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan fungsi Green untuk ODE/PDE pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fungsi Green untuk ODE/PDE pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini dengan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fungsi Green untuk ODE/PDE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE dalam keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fungsi Green untuk ODE/PDE, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Popper falsifikasi berhadapan paradigma Kuhn. Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fungsi Green untuk ODE/PDE.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fungsi Green untuk ODE/PDE, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini yang memuat fungsi Green untuk ODE/PDE: diketahui dan ditanyakan ditulis lebih dulu, pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) diterapkan pada fungsi Green untuk ODE/PDE baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fungsi Green untuk ODE/PDE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fungsi Green untuk ODE/PDE, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE") dan subbab berikutnya ("Sintesis sementara mengenai fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai fungsi Green untuk ODE/PDE", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem galat Monte Carlo menyusut sebanding 1/akar N dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fungsi Green untuk ODE/PDE ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai fungsi Green untuk ODE/PDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fungsi Green untuk ODE/PDE secara tepat dalam rangkaian keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fungsi Green untuk ODE/PDE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fungsi Green untuk ODE/PDE dalam keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); kerangka kerja terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fungsi Green untuk ODE/PDE sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Pembaca dikenalkan pada kosakata pokoknya — fungsi Green untuk ODE/PDE — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fungsi Green untuk ODE/PDE diringkas oleh pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fungsi Green untuk ODE/PDE pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fungsi Green untuk ODE/PDE dari awal sampai akhir: rumusan soal, penerapan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) pada fungsi Green untuk ODE/PDE, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fungsi Green untuk ODE/PDE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fungsi Green untuk ODE/PDE dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan fungsi Green untuk ODE/PDE" sebagai bekal masuk; tanpa bekal itu, fungsi Green untuk ODE/PDE kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan fungsi Green untuk ODE/PDE dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi di elektrodinamika". Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fungsi Green untuk ODE/PDE sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Batas keabsahan uraian tentang aplikasi di elektrodinamika</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui mekanisme aplikasi di elektrodinamika langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi di elektrodinamika; Penerapan aplikasi di elektrodinamika pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di elektrodinamika. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi di elektrodinamika sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi di elektrodinamika langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di elektrodinamika. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di elektrodinamika dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di elektrodinamika langkah demi langkah dalam batas keabsahan uraian tentang aplikasi di elektrodinamika</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di elektrodinamika sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Istilah penyusunnya — aplikasi di elektrodinamika — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi di elektrodinamika. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di elektrodinamika diringkas oleh pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di elektrodinamika pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di elektrodinamika dari awal sampai akhir: rumusan soal, penerapan pakem simetri kontinu berpasangan besaran kekal (Noether) pada aplikasi di elektrodinamika, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di elektrodinamika yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di elektrodinamika dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi di elektrodinamika. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di elektrodinamika meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi di elektrodinamika. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem syarat CFL membatasi langkah waktu skema eksplisit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di elektrodinamika sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di elektrodinamika rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang aplikasi di elektrodinamika. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di elektrodinamika. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di elektrodinamika tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aplikasi di elektrodinamika</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di elektrodinamika pada subbab ini</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; kerangka kerja terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di elektrodinamika, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Unsur istilah yang menyusunnya (aplikasi di elektrodinamika) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi di elektrodinamika umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di elektrodinamika.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di elektrodinamika, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi di elektrodinamika yang memuat aplikasi di elektrodinamika: diketahui dan ditanyakan ditulis lebih dulu, pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) diterapkan pada aplikasi di elektrodinamika baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di elektrodinamika diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di elektrodinamika, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di elektrodinamika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi di elektrodinamika langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi di elektrodinamika pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di elektrodinamika langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di elektrodinamika pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem syarat CFL membatasi langkah waktu skema eksplisit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di elektrodinamika pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di elektrodinamika. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di elektrodinamika dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di elektrodinamika pada kasus nyata dalam batas keabsahan uraian tentang aplikasi di elektrodinamika</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di elektrodinamika dipahami mengikuti pakem cabang Landasan dan Metode Fisika — simetri kontinu berpasangan besaran kekal (Noether). Unsur istilah yang menyusunnya (aplikasi di elektrodinamika) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi di elektrodinamika umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di elektrodinamika bertumpu pada pakem cabang ini: sistematik menggeser akurasi; acak menyebar presisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di elektrodinamika dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di elektrodinamika diambil kasus yang memuat aplikasi di elektrodinamika, lalu aplikasi di elektrodinamika dikerjakan mengikuti pakem galat Monte Carlo menyusut sebanding 1/akar N sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di elektrodinamika dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di elektrodinamika harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di elektrodinamika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di elektrodinamika") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di elektrodinamika dengan pakem velocity-Verlet menjaga energi dinamika molekular; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di elektrodinamika, kekeliruan khas pembaca adalah tertukar antara aplikasi di elektrodinamika dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di elektrodinamika. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di elektrodinamika tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di elektrodinamika dalam batas keabsahan uraian tentang aplikasi di elektrodinamika</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; kerangka kerja terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di elektrodinamika sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di elektrodinamika — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di elektrodinamika, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di elektrodinamika diringkas oleh pakem cabang berikut: syarat CFL membatasi langkah waktu skema eksplisit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di elektrodinamika pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di elektrodinamika dari awal sampai akhir: rumusan soal, penerapan pakem Popper falsifikasi berhadapan paradigma Kuhn pada aplikasi di elektrodinamika, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di elektrodinamika yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di elektrodinamika dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi di elektrodinamika. Ruang subbab sebelumnya ("Penerapan aplikasi di elektrodinamika pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di elektrodinamika pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem simetri kontinu berpasangan besaran kekal (Noether); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di elektrodinamika sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di elektrodinamika rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang aplikasi di elektrodinamika. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem syarat CFL membatasi langkah waktu skema eksplisit, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di elektrodinamika. Pada akhir subbab, pembaca sanggup membedakan aplikasi di elektrodinamika dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi di elektrodinamika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di elektrodinamika dalam batas keabsahan uraian tentang aplikasi di elektrodinamika</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di elektrodinamika dipahami mengikuti pakem cabang Landasan dan Metode Fisika — velocity-Verlet menjaga energi dinamika molekular. Unsur istilah yang menyusunnya (aplikasi di elektrodinamika) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi di elektrodinamika umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di elektrodinamika bertumpu pada pakem cabang ini: Popper falsifikasi berhadapan paradigma Kuhn. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di elektrodinamika dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di elektrodinamika diambil kasus yang memuat aplikasi di elektrodinamika, lalu aplikasi di elektrodinamika dikerjakan mengikuti pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di elektrodinamika dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di elektrodinamika harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di elektrodinamika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di elektrodinamika") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di elektrodinamika", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di elektrodinamika dengan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi di elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di elektrodinamika secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di elektrodinamika. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di elektrodinamika — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di elektrodinamika dalam batas keabsahan uraian tentang aplikasi di elektrodinamika</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di elektrodinamika, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Pembaca dikenalkan pada kosakata pokoknya — aplikasi di elektrodinamika — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di elektrodinamika, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di elektrodinamika.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di elektrodinamika, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi di elektrodinamika yang memuat aplikasi di elektrodinamika: diketahui dan ditanyakan ditulis lebih dulu, pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) diterapkan pada aplikasi di elektrodinamika baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di elektrodinamika diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di elektrodinamika, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi di elektrodinamika. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di elektrodinamika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di elektrodinamika" sebagai bekal masuk; tanpa bekal itu, aplikasi di elektrodinamika kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi di elektrodinamika untuk dipakai pada bab berikutnya, "Pendalaman: metode variasi parameter". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem simetri kontinu berpasangan besaran kekal (Noether) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Pendalaman: metode variasi parameter</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui besaran penentu dan hubungan dasar metode variasi parameter; Mekanisme metode variasi parameter langkah demi langkah; Penerapan metode variasi parameter pada kasus nyata; Sejarah singkat pemahaman tentang metode variasi parameter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: metode variasi parameter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian pendalaman: metode variasi parameter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode variasi parameter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: metode variasi parameter</li>
    <li>Pokok hubungan dasar metode variasi parameter pada subbab ini</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; kerangka kerja terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode variasi parameter dipahami mengikuti pakem cabang Landasan dan Metode Fisika — sistematik menggeser akurasi; acak menyebar presisi. Pembaca dikenalkan pada kosakata pokoknya — metode variasi parameter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: metode variasi parameter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode variasi parameter bertumpu pada pakem cabang ini: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode variasi parameter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: metode variasi parameter diambil kasus yang memuat metode variasi parameter, lalu metode variasi parameter dikerjakan mengikuti pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode variasi parameter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode variasi parameter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: metode variasi parameter. Ruang subbab berikutnya ("Mekanisme metode variasi parameter langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode variasi parameter meletakkan bekal bagi seluruh rangkaian pendalaman: metode variasi parameter. Ke depan, hasilnya diteruskan ke "Mekanisme metode variasi parameter langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan pendalaman: metode variasi parameter dengan pakem Bayes: posterior sebanding likelihood kali prior; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metode variasi parameter, kekeliruan khas pembaca adalah tertukar antara metode variasi parameter dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme metode variasi parameter langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian pendalaman: metode variasi parameter. Pada akhir subbab, pembaca sanggup membedakan metode variasi parameter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: metode variasi parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metode variasi parameter langkah demi langkah dalam pendalaman: metode variasi parameter</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); kerangka kerja terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode variasi parameter dipahami mengikuti pakem cabang Landasan dan Metode Fisika — integral kontur = 2 pi i kali jumlah residu (Cauchy). Unsur istilah yang menyusunnya (metode variasi parameter) diurai lebih dulu, sebab kekeliruan pada pendalaman: metode variasi parameter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode variasi parameter bertumpu pada pakem cabang ini: galat Monte Carlo menyusut sebanding 1/akar N. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode variasi parameter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: metode variasi parameter diambil kasus yang memuat metode variasi parameter, lalu metode variasi parameter dikerjakan mengikuti pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode variasi parameter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode variasi parameter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: metode variasi parameter. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metode variasi parameter") dan subbab berikutnya ("Penerapan metode variasi parameter pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan metode variasi parameter pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan pendalaman: metode variasi parameter dengan pakem sistematik menggeser akurasi; acak menyebar presisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metode variasi parameter, kekeliruan khas pembaca adalah tertukar antara metode variasi parameter dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan metode variasi parameter pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian pendalaman: metode variasi parameter. Pada akhir subbab, pembaca sanggup membedakan metode variasi parameter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: metode variasi parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan metode variasi parameter pada kasus nyata dalam pendalaman: metode variasi parameter</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Pembaca dikenalkan pada kosakata pokoknya — metode variasi parameter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: metode variasi parameter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: syarat CFL membatasi langkah waktu skema eksplisit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: metode variasi parameter yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem galat Monte Carlo menyusut sebanding 1/akar N diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme metode variasi parameter langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme metode variasi parameter langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metode variasi parameter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (syarat CFL membatasi langkah waktu skema eksplisit); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian pendalaman: metode variasi parameter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode variasi parameter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metode variasi parameter dalam pendalaman: metode variasi parameter</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; dimensi hitung terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode variasi parameter, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Unsur istilah yang menyusunnya (metode variasi parameter) diurai lebih dulu, sebab kekeliruan pada pendalaman: metode variasi parameter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode variasi parameter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode variasi parameter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: metode variasi parameter yang memuat metode variasi parameter: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 diterapkan pada metode variasi parameter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode variasi parameter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode variasi parameter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan metode variasi parameter pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan metode variasi parameter pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metode variasi parameter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem galat Monte Carlo menyusut sebanding 1/akar N dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam metode variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode variasi parameter secara tepat dalam rangkaian pendalaman: metode variasi parameter. Pada akhir subbab, pembaca sanggup membedakan metode variasi parameter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: metode variasi parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metode variasi parameter dalam pendalaman: metode variasi parameter</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; kerangka kerja terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode variasi parameter dipahami mengikuti pakem cabang Landasan dan Metode Fisika — velocity-Verlet menjaga energi dinamika molekular. Pembaca dikenalkan pada kosakata pokoknya — metode variasi parameter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: metode variasi parameter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode variasi parameter bertumpu pada pakem cabang ini: galat Monte Carlo menyusut sebanding 1/akar N. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode variasi parameter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: metode variasi parameter diambil kasus yang memuat metode variasi parameter, lalu metode variasi parameter dikerjakan mengikuti pakem syarat CFL membatasi langkah waktu skema eksplisit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode variasi parameter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode variasi parameter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: metode variasi parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metode variasi parameter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang metode variasi parameter" sebagai bekal masuk; tanpa bekal itu, metode variasi parameter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: metode variasi parameter untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter". Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan pendalaman: metode variasi parameter dengan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 24: Sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Green dan Metode Variasi Parameter" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Metode Matematika untuk Fisika). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini; Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem velocity-Verlet menjaga energi dinamika molekular dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; kerangka kerja terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem cabang ini: syarat CFL membatasi langkah waktu skema eksplisit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter dengan pakem sistematik menggeser akurasi; acak menyebar presisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: galat Monte Carlo menyusut sebanding 1/akar N. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem Bayes: posterior sebanding likelihood kali prior pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem syarat CFL membatasi langkah waktu skema eksplisit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistematik menggeser akurasi; acak menyebar presisi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem syarat CFL membatasi langkah waktu skema eksplisit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: integral kontur = 2 pi i kali jumlah residu (Cauchy). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem sistematik menggeser akurasi; acak menyebar presisi diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: fungsi Green dan Metode Variasi Parameter. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Metode Matematika untuk Fisika. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem simetri kontinu berpasangan besaran kekal (Noether) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
