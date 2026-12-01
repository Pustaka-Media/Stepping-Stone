<h1>Model M/M/c dan Analisis Biaya</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> Buku 31 M/M/c jalur ganda beserta tradeoff biaya tunggu terhadap layanan; model satu jalur menjadi milik Buku 30, antrean berkapasitas terbatas menjadi milik Buku 32.</p>

<details>
<summary><h2>Bab 1: Gagasan banyak pelayan</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui beberapa loket melayani satu antrean; Contoh antrean banyak loket; Memeriksa jumlah pelayan; Menyimpulkan jumlah loket. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gagasan banyak pelayan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Beberapa loket melayani satu antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan beberapa loket melayani satu antrean secara tepat dalam rangkaian gagasan banyak pelayan. Pada akhir subbab, pembaca sanggup membedakan beberapa loket melayani satu antrean dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan banyak pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok beberapa loket melayani satu antrean dalam gagasan banyak pelayan</li>
    <li>Kerangka: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; dimensi hitung terkait: reliabilitas RBD seri AND paralel redundansi dan Weibull beta</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah beberapa loket melayani satu antrean, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Istilah penyusunnya — beberapa loket melayani satu antrean — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan banyak pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks beberapa loket melayani satu antrean.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada beberapa loket melayani satu antrean, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan banyak pelayan yang memuat beberapa loket melayani satu antrean: diketahui dan ditanyakan ditulis lebih dulu, pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus diterapkan pada beberapa loket melayani satu antrean baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada beberapa loket melayani satu antrean diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada beberapa loket melayani satu antrean, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan banyak pelayan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh antrean banyak loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, beberapa loket melayani satu antrean meletakkan bekal bagi seluruh rangkaian gagasan banyak pelayan. Ke depan, hasilnya diteruskan ke "Contoh antrean banyak loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem Nash tanggapan terbaik dan strategi campuran titik pelana dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Contoh antrean banyak loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh antrean banyak loket secara tepat dalam rangkaian gagasan banyak pelayan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh antrean banyak loket — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh antrean banyak loket dalam gagasan banyak pelayan</li>
    <li>Kerangka: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; kerangka kerja terkait: reliabilitas RBD seri AND paralel redundansi dan Weibull beta</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh antrean banyak loket, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Istilah penyusunnya — contoh antrean banyak loket — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan banyak pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh antrean banyak loket.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh antrean banyak loket, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan banyak pelayan yang memuat contoh antrean banyak loket: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi diterapkan pada contoh antrean banyak loket baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh antrean banyak loket diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh antrean banyak loket, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan banyak pelayan. Ruang subbab sebelumnya ("Beberapa loket melayani satu antrean") dan subbab berikutnya ("Memeriksa jumlah pelayan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Beberapa loket melayani satu antrean" sebagai bekal masuk; tanpa bekal itu, contoh antrean banyak loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa jumlah pelayan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa jumlah pelayan secara tepat dalam rangkaian gagasan banyak pelayan. Pada akhir subbab, pembaca sanggup membedakan memeriksa jumlah pelayan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan banyak pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa jumlah pelayan dalam gagasan banyak pelayan</li>
    <li>Kerangka: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; dimensi hitung terkait: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa jumlah pelayan sebagaimana dirumuskan pakem cabang Matematika Terapan: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Unsur istilah yang menyusunnya (memeriksa jumlah pelayan) diurai lebih dulu, sebab kekeliruan pada gagasan banyak pelayan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa jumlah pelayan diringkas oleh pakem cabang berikut: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa jumlah pelayan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa jumlah pelayan dari awal sampai akhir: rumusan soal, penerapan pakem Nash tanggapan terbaik dan strategi campuran titik pelana pada memeriksa jumlah pelayan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa jumlah pelayan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa jumlah pelayan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan banyak pelayan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh antrean banyak loket") dan subbab berikutnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh antrean banyak loket" sebagai bekal masuk; tanpa bekal itu, memeriksa jumlah pelayan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan jumlah loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa jumlah pelayan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa jumlah pelayan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gagasan banyak pelayan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan jumlah loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan jumlah loket secara tepat dalam rangkaian gagasan banyak pelayan. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan jumlah loket dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan banyak pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan jumlah loket dalam gagasan banyak pelayan</li>
    <li>Kerangka: reliabilitas RBD seri AND paralel redundansi dan Weibull beta; kerangka kerja terkait: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan jumlah loket, dibaca persis dalam pakem cabang Matematika Terapan: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu. Istilah penyusunnya — menyimpulkan jumlah loket — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan banyak pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan jumlah loket.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan jumlah loket, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan banyak pelayan yang memuat menyimpulkan jumlah loket: diketahui dan ditanyakan ditulis lebih dulu, pakem antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W diterapkan pada menyimpulkan jumlah loket baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan jumlah loket diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan jumlah loket, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan banyak pelayan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa jumlah pelayan") dan subbab berikutnya ("Latihan menghitung ukuran antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa jumlah pelayan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan jumlah loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung ukuran antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung ukuran antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung ukuran antrean secara tepat dalam rangkaian gagasan banyak pelayan. Pada akhir subbab, pembaca sanggup membedakan latihan menghitung ukuran antrean dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan banyak pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung ukuran antrean dalam gagasan banyak pelayan</li>
    <li>Kerangka: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; dimensi hitung terkait: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menghitung ukuran antrean sebagaimana dirumuskan pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — latihan menghitung ukuran antrean — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gagasan banyak pelayan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menghitung ukuran antrean diringkas oleh pakem cabang berikut: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menghitung ukuran antrean pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menghitung ukuran antrean dari awal sampai akhir: rumusan soal, penerapan pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu pada latihan menghitung ukuran antrean, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menghitung ukuran antrean yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menghitung ukuran antrean dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan banyak pelayan. Ruang subbab sebelumnya ("Menyimpulkan jumlah loket") dan subbab berikutnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan jumlah loket" sebagai bekal masuk; tanpa bekal itu, latihan menghitung ukuran antrean kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat biaya antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menghitung ukuran antrean sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menghitung ukuran antrean rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gagasan banyak pelayan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Mencatat biaya antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat biaya antrean secara tepat dalam rangkaian gagasan banyak pelayan. Pada akhir subbab, pembaca sanggup membedakan mencatat biaya antrean dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan banyak pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat biaya antrean dalam gagasan banyak pelayan</li>
    <li>Kerangka: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n; kerangka kerja terkait: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat biaya antrean dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Istilah penyusunnya — mencatat biaya antrean — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan banyak pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat biaya antrean bertumpu pada pakem cabang ini: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat biaya antrean dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan banyak pelayan diambil kasus yang memuat mencatat biaya antrean, lalu mencatat biaya antrean dikerjakan mengikuti pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat biaya antrean dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat biaya antrean harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan banyak pelayan. Ruang subbab sebelumnya ("Latihan menghitung ukuran antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menghitung ukuran antrean" sebagai bekal masuk; tanpa bekal itu, mencatat biaya antrean kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gagasan banyak pelayan untuk dipakai pada bab berikutnya, "Syarat kestabilan banyak pelayan". Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan gagasan banyak pelayan dengan pakem Nash tanggapan terbaik dan strategi campuran titik pelana; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Syarat kestabilan banyak pelayan</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui nisbah laju per pelayan; Contoh antrean banyak loket; Memeriksa jumlah pelayan; Menyimpulkan jumlah loket. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan syarat kestabilan banyak pelayan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Nisbah laju per pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nisbah laju per pelayan secara tepat dalam rangkaian syarat kestabilan banyak pelayan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok nisbah laju per pelayan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok nisbah laju per pelayan dalam syarat kestabilan banyak pelayan</li>
    <li>Kerangka: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop; dimensi hitung terkait: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah nisbah laju per pelayan, dibaca persis dalam pakem cabang Matematika Terapan: Nash tanggapan terbaik dan strategi campuran titik pelana. Unsur istilah yang menyusunnya (nisbah laju per pelayan) diurai lebih dulu, sebab kekeliruan pada syarat kestabilan banyak pelayan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks nisbah laju per pelayan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada nisbah laju per pelayan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang syarat kestabilan banyak pelayan yang memuat nisbah laju per pelayan: diketahui dan ditanyakan ditulis lebih dulu, pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop diterapkan pada nisbah laju per pelayan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada nisbah laju per pelayan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada nisbah laju per pelayan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini syarat kestabilan banyak pelayan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh antrean banyak loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, nisbah laju per pelayan meletakkan bekal bagi seluruh rangkaian syarat kestabilan banyak pelayan. Ke depan, hasilnya diteruskan ke "Contoh antrean banyak loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada nisbah laju per pelayan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Contoh antrean banyak loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh antrean banyak loket secara tepat dalam rangkaian syarat kestabilan banyak pelayan. Pada akhir subbab, pembaca sanggup membedakan contoh antrean banyak loket dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam syarat kestabilan banyak pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh antrean banyak loket dalam syarat kestabilan banyak pelayan</li>
    <li>Kerangka: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W; kerangka kerja terkait: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh antrean banyak loket, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — contoh antrean banyak loket — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di syarat kestabilan banyak pelayan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh antrean banyak loket.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh antrean banyak loket, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang syarat kestabilan banyak pelayan yang memuat contoh antrean banyak loket: diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu diterapkan pada contoh antrean banyak loket baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh antrean banyak loket diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh antrean banyak loket, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini syarat kestabilan banyak pelayan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Nisbah laju per pelayan") dan subbab berikutnya ("Memeriksa jumlah pelayan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Nisbah laju per pelayan" sebagai bekal masuk; tanpa bekal itu, contoh antrean banyak loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa jumlah pelayan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh antrean banyak loket ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa jumlah pelayan secara tepat dalam rangkaian syarat kestabilan banyak pelayan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa jumlah pelayan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa jumlah pelayan dalam syarat kestabilan banyak pelayan</li>
    <li>Kerangka: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV; dimensi hitung terkait: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa jumlah pelayan dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — memeriksa jumlah pelayan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di syarat kestabilan banyak pelayan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa jumlah pelayan bertumpu pada pakem cabang ini: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa jumlah pelayan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi syarat kestabilan banyak pelayan diambil kasus yang memuat memeriksa jumlah pelayan, lalu memeriksa jumlah pelayan dikerjakan mengikuti pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa jumlah pelayan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa jumlah pelayan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam syarat kestabilan banyak pelayan. Ruang subbab sebelumnya ("Contoh antrean banyak loket") dan subbab berikutnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh antrean banyak loket" sebagai bekal masuk; tanpa bekal itu, memeriksa jumlah pelayan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan jumlah loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan syarat kestabilan banyak pelayan dengan pakem Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan jumlah loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan jumlah loket secara tepat dalam rangkaian syarat kestabilan banyak pelayan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan jumlah loket dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan jumlah loket dalam syarat kestabilan banyak pelayan</li>
    <li>Kerangka: Nash tanggapan terbaik dan strategi campuran titik pelana; kerangka kerja terkait: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan jumlah loket sebagaimana dirumuskan pakem cabang Matematika Terapan: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Unsur istilah yang menyusunnya (menyimpulkan jumlah loket) diurai lebih dulu, sebab kekeliruan pada syarat kestabilan banyak pelayan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan jumlah loket diringkas oleh pakem cabang berikut: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan jumlah loket pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan jumlah loket dari awal sampai akhir: rumusan soal, penerapan pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop pada menyimpulkan jumlah loket, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan jumlah loket yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan jumlah loket dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini syarat kestabilan banyak pelayan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa jumlah pelayan") dan subbab berikutnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa jumlah pelayan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan jumlah loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat biaya antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan jumlah loket sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat biaya antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat biaya antrean secara tepat dalam rangkaian syarat kestabilan banyak pelayan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat biaya antrean — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat biaya antrean dalam syarat kestabilan banyak pelayan</li>
    <li>Kerangka: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi; dimensi hitung terkait: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat biaya antrean dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (mencatat biaya antrean) diurai lebih dulu, sebab kekeliruan pada syarat kestabilan banyak pelayan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat biaya antrean bertumpu pada pakem cabang ini: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat biaya antrean dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi syarat kestabilan banyak pelayan diambil kasus yang memuat mencatat biaya antrean, lalu mencatat biaya antrean dikerjakan mengikuti pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat biaya antrean dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat biaya antrean harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam syarat kestabilan banyak pelayan. Ruang subbab sebelumnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan jumlah loket" sebagai bekal masuk; tanpa bekal itu, mencatat biaya antrean kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal syarat kestabilan banyak pelayan untuk dipakai pada bab berikutnya, "Peluang semua pelayan menganggur". Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan syarat kestabilan banyak pelayan dengan pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat biaya antrean, kekeliruan khas pembaca adalah tertukar antara mencatat biaya antrean dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Peluang semua pelayan menganggur</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui contoh antrean banyak loket; Memeriksa jumlah pelayan; Menyimpulkan jumlah loket; Mencatat biaya antrean. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peluang semua pelayan menganggur sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh antrean banyak loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh antrean banyak loket secara tepat dalam rangkaian peluang semua pelayan menganggur. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh antrean banyak loket — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh antrean banyak loket dalam peluang semua pelayan menganggur</li>
    <li>Kerangka: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; dimensi hitung terkait: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh antrean banyak loket, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (contoh antrean banyak loket) diurai lebih dulu, sebab kekeliruan pada peluang semua pelayan menganggur umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh antrean banyak loket.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh antrean banyak loket, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peluang semua pelayan menganggur yang memuat contoh antrean banyak loket: diketahui dan ditanyakan ditulis lebih dulu, pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta diterapkan pada contoh antrean banyak loket baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh antrean banyak loket diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh antrean banyak loket, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peluang semua pelayan menganggur. Ruang subbab berikutnya ("Memeriksa jumlah pelayan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh antrean banyak loket meletakkan bekal bagi seluruh rangkaian peluang semua pelayan menganggur. Ke depan, hasilnya diteruskan ke "Memeriksa jumlah pelayan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa jumlah pelayan secara tepat dalam rangkaian peluang semua pelayan menganggur. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa jumlah pelayan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa jumlah pelayan dalam peluang semua pelayan menganggur</li>
    <li>Kerangka: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; kerangka kerja terkait: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa jumlah pelayan, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — memeriksa jumlah pelayan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peluang semua pelayan menganggur, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa jumlah pelayan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa jumlah pelayan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peluang semua pelayan menganggur yang memuat memeriksa jumlah pelayan: diketahui dan ditanyakan ditulis lebih dulu, pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop diterapkan pada memeriksa jumlah pelayan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa jumlah pelayan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa jumlah pelayan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peluang semua pelayan menganggur. Ruang subbab sebelumnya ("Contoh antrean banyak loket") dan subbab berikutnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh antrean banyak loket" sebagai bekal masuk; tanpa bekal itu, memeriksa jumlah pelayan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan jumlah loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan jumlah loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan jumlah loket secara tepat dalam rangkaian peluang semua pelayan menganggur. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan jumlah loket — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan jumlah loket dalam peluang semua pelayan menganggur</li>
    <li>Kerangka: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; dimensi hitung terkait: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan jumlah loket sebagaimana dirumuskan pakem cabang Matematika Terapan: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Unsur istilah yang menyusunnya (menyimpulkan jumlah loket) diurai lebih dulu, sebab kekeliruan pada peluang semua pelayan menganggur umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan jumlah loket diringkas oleh pakem cabang berikut: Nash tanggapan terbaik dan strategi campuran titik pelana. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan jumlah loket pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan jumlah loket dari awal sampai akhir: rumusan soal, penerapan pakem antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W pada menyimpulkan jumlah loket, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan jumlah loket yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan jumlah loket dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peluang semua pelayan menganggur. Ruang subbab sebelumnya ("Memeriksa jumlah pelayan") dan subbab berikutnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa jumlah pelayan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan jumlah loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat biaya antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan jumlah loket sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat biaya antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat biaya antrean secara tepat dalam rangkaian peluang semua pelayan menganggur. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat biaya antrean dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat biaya antrean dalam peluang semua pelayan menganggur</li>
    <li>Kerangka: reliabilitas RBD seri AND paralel redundansi dan Weibull beta; kerangka kerja terkait: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat biaya antrean sebagaimana dirumuskan pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (mencatat biaya antrean) diurai lebih dulu, sebab kekeliruan pada peluang semua pelayan menganggur umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat biaya antrean diringkas oleh pakem cabang berikut: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat biaya antrean pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat biaya antrean dari awal sampai akhir: rumusan soal, penerapan pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV pada mencatat biaya antrean, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat biaya antrean yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat biaya antrean dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peluang semua pelayan menganggur dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan jumlah loket") dan subbab berikutnya ("Latihan menghitung ukuran antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan jumlah loket" sebagai bekal masuk; tanpa bekal itu, mencatat biaya antrean kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung ukuran antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat biaya antrean sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat biaya antrean rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peluang semua pelayan menganggur. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung ukuran antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung ukuran antrean secara tepat dalam rangkaian peluang semua pelayan menganggur. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menghitung ukuran antrean — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung ukuran antrean dalam peluang semua pelayan menganggur</li>
    <li>Kerangka: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; dimensi hitung terkait: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menghitung ukuran antrean dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — latihan menghitung ukuran antrean — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peluang semua pelayan menganggur, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menghitung ukuran antrean bertumpu pada pakem cabang ini: Nash tanggapan terbaik dan strategi campuran titik pelana. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menghitung ukuran antrean dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peluang semua pelayan menganggur diambil kasus yang memuat latihan menghitung ukuran antrean, lalu latihan menghitung ukuran antrean dikerjakan mengikuti pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menghitung ukuran antrean dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menghitung ukuran antrean harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peluang semua pelayan menganggur. Ruang subbab sebelumnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat biaya antrean" sebagai bekal masuk; tanpa bekal itu, latihan menghitung ukuran antrean kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peluang semua pelayan menganggur untuk dipakai pada bab berikutnya, "Peluang pelanggan menunggu". Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan peluang semua pelayan menganggur dengan pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menghitung ukuran antrean, kekeliruan khas pembaca adalah tertukar antara latihan menghitung ukuran antrean dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Peluang pelanggan menunggu</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui contoh antrean banyak loket; Memeriksa jumlah pelayan; Menyimpulkan jumlah loket; Mencatat biaya antrean. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peluang pelanggan menunggu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh antrean banyak loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh antrean banyak loket secara tepat dalam rangkaian peluang pelanggan menunggu. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh antrean banyak loket dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh antrean banyak loket dalam peluang pelanggan menunggu</li>
    <li>Kerangka: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n; dimensi hitung terkait: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh antrean banyak loket, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (contoh antrean banyak loket) diurai lebih dulu, sebab kekeliruan pada peluang pelanggan menunggu umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh antrean banyak loket.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh antrean banyak loket, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peluang pelanggan menunggu yang memuat contoh antrean banyak loket: diketahui dan ditanyakan ditulis lebih dulu, pakem Nash tanggapan terbaik dan strategi campuran titik pelana diterapkan pada contoh antrean banyak loket baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh antrean banyak loket diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh antrean banyak loket, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peluang pelanggan menunggu dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa jumlah pelayan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh antrean banyak loket meletakkan bekal bagi seluruh rangkaian peluang pelanggan menunggu. Ke depan, hasilnya diteruskan ke "Memeriksa jumlah pelayan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa jumlah pelayan secara tepat dalam rangkaian peluang pelanggan menunggu. Pada akhir subbab, pembaca sanggup membedakan memeriksa jumlah pelayan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam peluang pelanggan menunggu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa jumlah pelayan dalam peluang pelanggan menunggu</li>
    <li>Kerangka: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop; kerangka kerja terkait: Nash tanggapan terbaik dan strategi campuran titik pelana</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa jumlah pelayan sebagaimana dirumuskan pakem cabang Matematika Terapan: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Istilah penyusunnya — memeriksa jumlah pelayan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peluang pelanggan menunggu. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa jumlah pelayan diringkas oleh pakem cabang berikut: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa jumlah pelayan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa jumlah pelayan dari awal sampai akhir: rumusan soal, penerapan pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi pada memeriksa jumlah pelayan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa jumlah pelayan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa jumlah pelayan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peluang pelanggan menunggu. Ruang subbab sebelumnya ("Contoh antrean banyak loket") dan subbab berikutnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh antrean banyak loket" sebagai bekal masuk; tanpa bekal itu, memeriksa jumlah pelayan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan jumlah loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa jumlah pelayan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan jumlah loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan jumlah loket secara tepat dalam rangkaian peluang pelanggan menunggu. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan jumlah loket tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan jumlah loket dalam peluang pelanggan menunggu</li>
    <li>Kerangka: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W; dimensi hitung terkait: Nash tanggapan terbaik dan strategi campuran titik pelana</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan jumlah loket dipahami mengikuti pakem cabang Matematika Terapan — Nash tanggapan terbaik dan strategi campuran titik pelana. Istilah penyusunnya — menyimpulkan jumlah loket — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peluang pelanggan menunggu. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan jumlah loket bertumpu pada pakem cabang ini: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan jumlah loket dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peluang pelanggan menunggu diambil kasus yang memuat menyimpulkan jumlah loket, lalu menyimpulkan jumlah loket dikerjakan mengikuti pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan jumlah loket dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan jumlah loket harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peluang pelanggan menunggu dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa jumlah pelayan") dan subbab berikutnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa jumlah pelayan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan jumlah loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat biaya antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan peluang pelanggan menunggu dengan pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat biaya antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat biaya antrean secara tepat dalam rangkaian peluang pelanggan menunggu. Pada akhir subbab, pembaca sanggup membedakan mencatat biaya antrean dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam peluang pelanggan menunggu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat biaya antrean dalam peluang pelanggan menunggu</li>
    <li>Kerangka: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV; kerangka kerja terkait: Nash tanggapan terbaik dan strategi campuran titik pelana</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat biaya antrean, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (mencatat biaya antrean) diurai lebih dulu, sebab kekeliruan pada peluang pelanggan menunggu umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat biaya antrean.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat biaya antrean, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peluang pelanggan menunggu yang memuat mencatat biaya antrean: diketahui dan ditanyakan ditulis lebih dulu, pakem Nash tanggapan terbaik dan strategi campuran titik pelana diterapkan pada mencatat biaya antrean baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat biaya antrean diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat biaya antrean, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peluang pelanggan menunggu. Ruang subbab sebelumnya ("Menyimpulkan jumlah loket") dan subbab berikutnya ("Latihan menghitung ukuran antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan jumlah loket" sebagai bekal masuk; tanpa bekal itu, mencatat biaya antrean kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung ukuran antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mencatat biaya antrean ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung ukuran antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung ukuran antrean secara tepat dalam rangkaian peluang pelanggan menunggu. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menghitung ukuran antrean dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung ukuran antrean dalam peluang pelanggan menunggu</li>
    <li>Kerangka: Nash tanggapan terbaik dan strategi campuran titik pelana; dimensi hitung terkait: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menghitung ukuran antrean sebagaimana dirumuskan pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (latihan menghitung ukuran antrean) diurai lebih dulu, sebab kekeliruan pada peluang pelanggan menunggu umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menghitung ukuran antrean diringkas oleh pakem cabang berikut: Nash tanggapan terbaik dan strategi campuran titik pelana. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menghitung ukuran antrean pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menghitung ukuran antrean dari awal sampai akhir: rumusan soal, penerapan pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop pada latihan menghitung ukuran antrean, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menghitung ukuran antrean yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menghitung ukuran antrean dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peluang pelanggan menunggu. Ruang subbab sebelumnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat biaya antrean" sebagai bekal masuk; tanpa bekal itu, latihan menghitung ukuran antrean kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peluang pelanggan menunggu untuk dipakai pada bab berikutnya, "Jumlah rata-rata dalam antrean". Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menghitung ukuran antrean sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menghitung ukuran antrean rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peluang pelanggan menunggu. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Nash tanggapan terbaik dan strategi campuran titik pelana, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Jumlah rata-rata dalam antrean</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui contoh antrean banyak loket; Memeriksa jumlah pelayan; Menyimpulkan jumlah loket; Mencatat biaya antrean. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan jumlah rata-rata dalam antrean sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh antrean banyak loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh antrean banyak loket secara tepat dalam rangkaian jumlah rata-rata dalam antrean. Pada akhir subbab, pembaca sanggup membedakan contoh antrean banyak loket dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam jumlah rata-rata dalam antrean.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh antrean banyak loket dalam jumlah rata-rata dalam antrean</li>
    <li>Kerangka: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi; dimensi hitung terkait: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh antrean banyak loket dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — contoh antrean banyak loket — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di jumlah rata-rata dalam antrean, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh antrean banyak loket bertumpu pada pakem cabang ini: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh antrean banyak loket dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi jumlah rata-rata dalam antrean diambil kasus yang memuat contoh antrean banyak loket, lalu contoh antrean banyak loket dikerjakan mengikuti pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh antrean banyak loket dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh antrean banyak loket harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam jumlah rata-rata dalam antrean. Ruang subbab berikutnya ("Memeriksa jumlah pelayan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh antrean banyak loket meletakkan bekal bagi seluruh rangkaian jumlah rata-rata dalam antrean. Ke depan, hasilnya diteruskan ke "Memeriksa jumlah pelayan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan jumlah rata-rata dalam antrean dengan pakem Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa jumlah pelayan secara tepat dalam rangkaian jumlah rata-rata dalam antrean. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa jumlah pelayan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa jumlah pelayan dalam jumlah rata-rata dalam antrean</li>
    <li>Kerangka: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; kerangka kerja terkait: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa jumlah pelayan dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (memeriksa jumlah pelayan) diurai lebih dulu, sebab kekeliruan pada jumlah rata-rata dalam antrean umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa jumlah pelayan bertumpu pada pakem cabang ini: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa jumlah pelayan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi jumlah rata-rata dalam antrean diambil kasus yang memuat memeriksa jumlah pelayan, lalu memeriksa jumlah pelayan dikerjakan mengikuti pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa jumlah pelayan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa jumlah pelayan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam jumlah rata-rata dalam antrean. Ruang subbab sebelumnya ("Contoh antrean banyak loket") dan subbab berikutnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh antrean banyak loket" sebagai bekal masuk; tanpa bekal itu, memeriksa jumlah pelayan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan jumlah loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan jumlah rata-rata dalam antrean dengan pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan jumlah loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan jumlah loket secara tepat dalam rangkaian jumlah rata-rata dalam antrean. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan jumlah loket dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan jumlah loket dalam jumlah rata-rata dalam antrean</li>
    <li>Kerangka: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; dimensi hitung terkait: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan jumlah loket sebagaimana dirumuskan pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (menyimpulkan jumlah loket) diurai lebih dulu, sebab kekeliruan pada jumlah rata-rata dalam antrean umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan jumlah loket diringkas oleh pakem cabang berikut: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan jumlah loket pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan jumlah loket dari awal sampai akhir: rumusan soal, penerapan pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV pada menyimpulkan jumlah loket, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan jumlah loket yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan jumlah loket dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini jumlah rata-rata dalam antrean dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa jumlah pelayan") dan subbab berikutnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa jumlah pelayan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan jumlah loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat biaya antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan jumlah loket sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat biaya antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat biaya antrean secara tepat dalam rangkaian jumlah rata-rata dalam antrean. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat biaya antrean dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat biaya antrean dalam jumlah rata-rata dalam antrean</li>
    <li>Kerangka: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; kerangka kerja terkait: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat biaya antrean dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — mencatat biaya antrean — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di jumlah rata-rata dalam antrean, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat biaya antrean bertumpu pada pakem cabang ini: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat biaya antrean dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi jumlah rata-rata dalam antrean diambil kasus yang memuat mencatat biaya antrean, lalu mencatat biaya antrean dikerjakan mengikuti pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat biaya antrean dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat biaya antrean harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam jumlah rata-rata dalam antrean. Ruang subbab sebelumnya ("Menyimpulkan jumlah loket") dan subbab berikutnya ("Latihan menghitung ukuran antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan jumlah loket" sebagai bekal masuk; tanpa bekal itu, mencatat biaya antrean kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung ukuran antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan jumlah rata-rata dalam antrean dengan pakem Nash tanggapan terbaik dan strategi campuran titik pelana; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung ukuran antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung ukuran antrean secara tepat dalam rangkaian jumlah rata-rata dalam antrean. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menghitung ukuran antrean dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung ukuran antrean dalam jumlah rata-rata dalam antrean</li>
    <li>Kerangka: reliabilitas RBD seri AND paralel redundansi dan Weibull beta; dimensi hitung terkait: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menghitung ukuran antrean dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — latihan menghitung ukuran antrean — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di jumlah rata-rata dalam antrean, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menghitung ukuran antrean bertumpu pada pakem cabang ini: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menghitung ukuran antrean dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi jumlah rata-rata dalam antrean diambil kasus yang memuat latihan menghitung ukuran antrean, lalu latihan menghitung ukuran antrean dikerjakan mengikuti pakem Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menghitung ukuran antrean dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menghitung ukuran antrean harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam jumlah rata-rata dalam antrean. Ruang subbab sebelumnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat biaya antrean" sebagai bekal masuk; tanpa bekal itu, latihan menghitung ukuran antrean kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal jumlah rata-rata dalam antrean untuk dipakai pada bab berikutnya, "Waktu rata-rata menunggu". Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan jumlah rata-rata dalam antrean dengan pakem dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menghitung ukuran antrean, kekeliruan khas pembaca adalah tertukar antara latihan menghitung ukuran antrean dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Waktu rata-rata menunggu</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui contoh antrean banyak loket; Memeriksa jumlah pelayan; Menyimpulkan jumlah loket; Mencatat biaya antrean. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan waktu rata-rata menunggu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh antrean banyak loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh antrean banyak loket secara tepat dalam rangkaian waktu rata-rata menunggu. Pada akhir subbab, pembaca sanggup membedakan contoh antrean banyak loket dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam waktu rata-rata menunggu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh antrean banyak loket dalam waktu rata-rata menunggu</li>
    <li>Kerangka: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; dimensi hitung terkait: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh antrean banyak loket sebagaimana dirumuskan pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — contoh antrean banyak loket — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di waktu rata-rata menunggu, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh antrean banyak loket diringkas oleh pakem cabang berikut: Nash tanggapan terbaik dan strategi campuran titik pelana. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh antrean banyak loket pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh antrean banyak loket dari awal sampai akhir: rumusan soal, penerapan pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV pada contoh antrean banyak loket, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh antrean banyak loket yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh antrean banyak loket dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini waktu rata-rata menunggu dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa jumlah pelayan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh antrean banyak loket meletakkan bekal bagi seluruh rangkaian waktu rata-rata menunggu. Ke depan, hasilnya diteruskan ke "Memeriksa jumlah pelayan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh antrean banyak loket sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa jumlah pelayan secara tepat dalam rangkaian waktu rata-rata menunggu. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa jumlah pelayan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa jumlah pelayan dalam waktu rata-rata menunggu</li>
    <li>Kerangka: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n; kerangka kerja terkait: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa jumlah pelayan, dibaca persis dalam pakem cabang Matematika Terapan: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Unsur istilah yang menyusunnya (memeriksa jumlah pelayan) diurai lebih dulu, sebab kekeliruan pada waktu rata-rata menunggu umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Nash tanggapan terbaik dan strategi campuran titik pelana. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa jumlah pelayan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa jumlah pelayan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang waktu rata-rata menunggu yang memuat memeriksa jumlah pelayan: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n diterapkan pada memeriksa jumlah pelayan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa jumlah pelayan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa jumlah pelayan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam waktu rata-rata menunggu. Ruang subbab sebelumnya ("Contoh antrean banyak loket") dan subbab berikutnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh antrean banyak loket" sebagai bekal masuk; tanpa bekal itu, memeriksa jumlah pelayan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan jumlah loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan jumlah loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan jumlah loket secara tepat dalam rangkaian waktu rata-rata menunggu. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan jumlah loket tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan jumlah loket dalam waktu rata-rata menunggu</li>
    <li>Kerangka: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop; dimensi hitung terkait: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan jumlah loket sebagaimana dirumuskan pakem cabang Matematika Terapan: Nash tanggapan terbaik dan strategi campuran titik pelana. Istilah penyusunnya — menyimpulkan jumlah loket — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam waktu rata-rata menunggu. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan jumlah loket diringkas oleh pakem cabang berikut: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan jumlah loket pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan jumlah loket dari awal sampai akhir: rumusan soal, penerapan pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop pada menyimpulkan jumlah loket, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan jumlah loket yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan jumlah loket dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam waktu rata-rata menunggu. Ruang subbab sebelumnya ("Memeriksa jumlah pelayan") dan subbab berikutnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa jumlah pelayan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan jumlah loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat biaya antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan jumlah loket sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat biaya antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat biaya antrean secara tepat dalam rangkaian waktu rata-rata menunggu. Pada akhir subbab, pembaca sanggup membedakan mencatat biaya antrean dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam waktu rata-rata menunggu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat biaya antrean dalam waktu rata-rata menunggu</li>
    <li>Kerangka: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W; kerangka kerja terkait: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat biaya antrean sebagaimana dirumuskan pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Istilah penyusunnya — mencatat biaya antrean — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam waktu rata-rata menunggu. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat biaya antrean diringkas oleh pakem cabang berikut: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat biaya antrean pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat biaya antrean dari awal sampai akhir: rumusan soal, penerapan pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus pada mencatat biaya antrean, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat biaya antrean yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat biaya antrean dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini waktu rata-rata menunggu dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan jumlah loket") dan subbab berikutnya ("Latihan menghitung ukuran antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan jumlah loket" sebagai bekal masuk; tanpa bekal itu, mencatat biaya antrean kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung ukuran antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat biaya antrean sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat biaya antrean rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam waktu rata-rata menunggu. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung ukuran antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung ukuran antrean secara tepat dalam rangkaian waktu rata-rata menunggu. Pada akhir subbab, pembaca sanggup membedakan latihan menghitung ukuran antrean dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam waktu rata-rata menunggu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung ukuran antrean dalam waktu rata-rata menunggu</li>
    <li>Kerangka: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV; dimensi hitung terkait: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menghitung ukuran antrean dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (latihan menghitung ukuran antrean) diurai lebih dulu, sebab kekeliruan pada waktu rata-rata menunggu umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menghitung ukuran antrean bertumpu pada pakem cabang ini: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menghitung ukuran antrean dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi waktu rata-rata menunggu diambil kasus yang memuat latihan menghitung ukuran antrean, lalu latihan menghitung ukuran antrean dikerjakan mengikuti pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menghitung ukuran antrean dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menghitung ukuran antrean harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam waktu rata-rata menunggu. Ruang subbab sebelumnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat biaya antrean" sebagai bekal masuk; tanpa bekal itu, latihan menghitung ukuran antrean kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal waktu rata-rata menunggu untuk dipakai pada bab berikutnya, "Waktu rata-rata dalam sistem". Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan waktu rata-rata menunggu dengan pakem Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menghitung ukuran antrean, kekeliruan khas pembaca adalah tertukar antara latihan menghitung ukuran antrean dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Waktu rata-rata dalam sistem</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui contoh antrean banyak loket; Memeriksa jumlah pelayan; Menyimpulkan jumlah loket; Mencatat biaya antrean. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan waktu rata-rata dalam sistem sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh antrean banyak loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh antrean banyak loket secara tepat dalam rangkaian waktu rata-rata dalam sistem. Pada akhir subbab, pembaca sanggup membedakan contoh antrean banyak loket dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam waktu rata-rata dalam sistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh antrean banyak loket dalam waktu rata-rata dalam sistem</li>
    <li>Kerangka: Nash tanggapan terbaik dan strategi campuran titik pelana; dimensi hitung terkait: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh antrean banyak loket dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (contoh antrean banyak loket) diurai lebih dulu, sebab kekeliruan pada waktu rata-rata dalam sistem umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh antrean banyak loket bertumpu pada pakem cabang ini: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh antrean banyak loket dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi waktu rata-rata dalam sistem diambil kasus yang memuat contoh antrean banyak loket, lalu contoh antrean banyak loket dikerjakan mengikuti pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh antrean banyak loket dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh antrean banyak loket harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam waktu rata-rata dalam sistem. Ruang subbab berikutnya ("Memeriksa jumlah pelayan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh antrean banyak loket meletakkan bekal bagi seluruh rangkaian waktu rata-rata dalam sistem. Ke depan, hasilnya diteruskan ke "Memeriksa jumlah pelayan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan waktu rata-rata dalam sistem dengan pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa jumlah pelayan secara tepat dalam rangkaian waktu rata-rata dalam sistem. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa jumlah pelayan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa jumlah pelayan dalam waktu rata-rata dalam sistem</li>
    <li>Kerangka: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi; kerangka kerja terkait: reliabilitas RBD seri AND paralel redundansi dan Weibull beta</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa jumlah pelayan, dibaca persis dalam pakem cabang Matematika Terapan: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV. Istilah penyusunnya — memeriksa jumlah pelayan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam waktu rata-rata dalam sistem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa jumlah pelayan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa jumlah pelayan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang waktu rata-rata dalam sistem yang memuat memeriksa jumlah pelayan: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi diterapkan pada memeriksa jumlah pelayan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa jumlah pelayan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa jumlah pelayan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini waktu rata-rata dalam sistem dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh antrean banyak loket") dan subbab berikutnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh antrean banyak loket" sebagai bekal masuk; tanpa bekal itu, memeriksa jumlah pelayan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan jumlah loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan jumlah loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan jumlah loket secara tepat dalam rangkaian waktu rata-rata dalam sistem. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan jumlah loket dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan jumlah loket dalam waktu rata-rata dalam sistem</li>
    <li>Kerangka: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; dimensi hitung terkait: reliabilitas RBD seri AND paralel redundansi dan Weibull beta</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan jumlah loket, dibaca persis dalam pakem cabang Matematika Terapan: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu. Unsur istilah yang menyusunnya (menyimpulkan jumlah loket) diurai lebih dulu, sebab kekeliruan pada waktu rata-rata dalam sistem umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan jumlah loket.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan jumlah loket, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang waktu rata-rata dalam sistem yang memuat menyimpulkan jumlah loket: diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu diterapkan pada menyimpulkan jumlah loket baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan jumlah loket diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan jumlah loket, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini waktu rata-rata dalam sistem dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa jumlah pelayan") dan subbab berikutnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa jumlah pelayan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan jumlah loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat biaya antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat biaya antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat biaya antrean secara tepat dalam rangkaian waktu rata-rata dalam sistem. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat biaya antrean tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat biaya antrean dalam waktu rata-rata dalam sistem</li>
    <li>Kerangka: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; kerangka kerja terkait: reliabilitas RBD seri AND paralel redundansi dan Weibull beta</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat biaya antrean sebagaimana dirumuskan pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — mencatat biaya antrean — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di waktu rata-rata dalam sistem, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat biaya antrean diringkas oleh pakem cabang berikut: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat biaya antrean pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat biaya antrean dari awal sampai akhir: rumusan soal, penerapan pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu pada mencatat biaya antrean, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat biaya antrean yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat biaya antrean dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam waktu rata-rata dalam sistem. Ruang subbab sebelumnya ("Menyimpulkan jumlah loket") dan subbab berikutnya ("Latihan menghitung ukuran antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan jumlah loket" sebagai bekal masuk; tanpa bekal itu, mencatat biaya antrean kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung ukuran antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat biaya antrean sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat biaya antrean rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam waktu rata-rata dalam sistem. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung ukuran antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung ukuran antrean secara tepat dalam rangkaian waktu rata-rata dalam sistem. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menghitung ukuran antrean tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung ukuran antrean dalam waktu rata-rata dalam sistem</li>
    <li>Kerangka: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; dimensi hitung terkait: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menghitung ukuran antrean, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (latihan menghitung ukuran antrean) diurai lebih dulu, sebab kekeliruan pada waktu rata-rata dalam sistem umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menghitung ukuran antrean.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menghitung ukuran antrean, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang waktu rata-rata dalam sistem yang memuat latihan menghitung ukuran antrean: diketahui dan ditanyakan ditulis lebih dulu, pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta diterapkan pada latihan menghitung ukuran antrean baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menghitung ukuran antrean diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menghitung ukuran antrean, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam waktu rata-rata dalam sistem. Ruang subbab sebelumnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat biaya antrean" sebagai bekal masuk; tanpa bekal itu, latihan menghitung ukuran antrean kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal waktu rata-rata dalam sistem untuk dipakai pada bab berikutnya, "Membandingkan satu dan dua pelayan". Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menghitung ukuran antrean ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Membandingkan satu dan dua pelayan</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui contoh satu lawan dua loket; Memeriksa jumlah pelayan; Menyimpulkan jumlah loket; Mencatat biaya antrean. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan membandingkan satu dan dua pelayan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh satu lawan dua loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh satu lawan dua loket secara tepat dalam rangkaian membandingkan satu dan dua pelayan. Pada akhir subbab, pembaca sanggup membedakan contoh satu lawan dua loket dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam membandingkan satu dan dua pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh satu lawan dua loket dalam membandingkan satu dan dua pelayan</li>
    <li>Kerangka: reliabilitas RBD seri AND paralel redundansi dan Weibull beta; dimensi hitung terkait: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh satu lawan dua loket, dibaca persis dalam pakem cabang Matematika Terapan: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa. Unsur istilah yang menyusunnya (contoh satu lawan dua loket) diurai lebih dulu, sebab kekeliruan pada membandingkan satu dan dua pelayan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh satu lawan dua loket.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh satu lawan dua loket, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang membandingkan satu dan dua pelayan yang memuat contoh satu lawan dua loket: diketahui dan ditanyakan ditulis lebih dulu, pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV diterapkan pada contoh satu lawan dua loket baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh satu lawan dua loket diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh satu lawan dua loket, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam membandingkan satu dan dua pelayan. Ruang subbab berikutnya ("Memeriksa jumlah pelayan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh satu lawan dua loket meletakkan bekal bagi seluruh rangkaian membandingkan satu dan dua pelayan. Ke depan, hasilnya diteruskan ke "Memeriksa jumlah pelayan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh satu lawan dua loket ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa jumlah pelayan secara tepat dalam rangkaian membandingkan satu dan dua pelayan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa jumlah pelayan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa jumlah pelayan dalam membandingkan satu dan dua pelayan</li>
    <li>Kerangka: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; kerangka kerja terkait: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa jumlah pelayan sebagaimana dirumuskan pakem cabang Matematika Terapan: Nash tanggapan terbaik dan strategi campuran titik pelana. Unsur istilah yang menyusunnya (memeriksa jumlah pelayan) diurai lebih dulu, sebab kekeliruan pada membandingkan satu dan dua pelayan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa jumlah pelayan diringkas oleh pakem cabang berikut: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa jumlah pelayan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa jumlah pelayan dari awal sampai akhir: rumusan soal, penerapan pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus pada memeriksa jumlah pelayan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa jumlah pelayan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa jumlah pelayan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam membandingkan satu dan dua pelayan. Ruang subbab sebelumnya ("Contoh satu lawan dua loket") dan subbab berikutnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh satu lawan dua loket" sebagai bekal masuk; tanpa bekal itu, memeriksa jumlah pelayan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan jumlah loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa jumlah pelayan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa jumlah pelayan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam membandingkan satu dan dua pelayan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan jumlah loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan jumlah loket secara tepat dalam rangkaian membandingkan satu dan dua pelayan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan jumlah loket dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan jumlah loket dalam membandingkan satu dan dua pelayan</li>
    <li>Kerangka: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n; dimensi hitung terkait: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan jumlah loket, dibaca persis dalam pakem cabang Matematika Terapan: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan jumlah loket — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di membandingkan satu dan dua pelayan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan jumlah loket.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan jumlah loket, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang membandingkan satu dan dua pelayan yang memuat menyimpulkan jumlah loket: diketahui dan ditanyakan ditulis lebih dulu, pakem Nash tanggapan terbaik dan strategi campuran titik pelana diterapkan pada menyimpulkan jumlah loket baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan jumlah loket diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan jumlah loket, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam membandingkan satu dan dua pelayan. Ruang subbab sebelumnya ("Memeriksa jumlah pelayan") dan subbab berikutnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa jumlah pelayan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan jumlah loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat biaya antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat biaya antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat biaya antrean secara tepat dalam rangkaian membandingkan satu dan dua pelayan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat biaya antrean dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat biaya antrean dalam membandingkan satu dan dua pelayan</li>
    <li>Kerangka: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop; kerangka kerja terkait: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat biaya antrean sebagaimana dirumuskan pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Istilah penyusunnya — mencatat biaya antrean — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam membandingkan satu dan dua pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat biaya antrean diringkas oleh pakem cabang berikut: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat biaya antrean pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat biaya antrean dari awal sampai akhir: rumusan soal, penerapan pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV pada mencatat biaya antrean, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat biaya antrean yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat biaya antrean dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam membandingkan satu dan dua pelayan. Ruang subbab sebelumnya ("Menyimpulkan jumlah loket") dan subbab berikutnya ("Latihan menghitung ukuran antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan jumlah loket" sebagai bekal masuk; tanpa bekal itu, mencatat biaya antrean kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung ukuran antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat biaya antrean sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung ukuran antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung ukuran antrean secara tepat dalam rangkaian membandingkan satu dan dua pelayan. Pada akhir subbab, pembaca sanggup membedakan latihan menghitung ukuran antrean dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam membandingkan satu dan dua pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung ukuran antrean dalam membandingkan satu dan dua pelayan</li>
    <li>Kerangka: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W; dimensi hitung terkait: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menghitung ukuran antrean, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (latihan menghitung ukuran antrean) diurai lebih dulu, sebab kekeliruan pada membandingkan satu dan dua pelayan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Nash tanggapan terbaik dan strategi campuran titik pelana. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menghitung ukuran antrean.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menghitung ukuran antrean, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang membandingkan satu dan dua pelayan yang memuat latihan menghitung ukuran antrean: diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu diterapkan pada latihan menghitung ukuran antrean baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menghitung ukuran antrean diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menghitung ukuran antrean, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini membandingkan satu dan dua pelayan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat biaya antrean" sebagai bekal masuk; tanpa bekal itu, latihan menghitung ukuran antrean kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal membandingkan satu dan dua pelayan untuk dipakai pada bab berikutnya, "Biaya menunggu dan biaya pelayanan". Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menghitung ukuran antrean ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Nash tanggapan terbaik dan strategi campuran titik pelana); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Biaya menunggu dan biaya pelayanan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui contoh antrean banyak loket; Memeriksa jumlah pelayan; Menyimpulkan jumlah loket; Mencatat biaya antrean. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan biaya menunggu dan biaya pelayanan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh antrean banyak loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh antrean banyak loket secara tepat dalam rangkaian biaya menunggu dan biaya pelayanan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh antrean banyak loket dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh antrean banyak loket dalam biaya menunggu dan biaya pelayanan</li>
    <li>Kerangka: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV; dimensi hitung terkait: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh antrean banyak loket dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Istilah penyusunnya — contoh antrean banyak loket — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam biaya menunggu dan biaya pelayanan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh antrean banyak loket bertumpu pada pakem cabang ini: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh antrean banyak loket dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi biaya menunggu dan biaya pelayanan diambil kasus yang memuat contoh antrean banyak loket, lalu contoh antrean banyak loket dikerjakan mengikuti pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh antrean banyak loket dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh antrean banyak loket harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini biaya menunggu dan biaya pelayanan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa jumlah pelayan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh antrean banyak loket meletakkan bekal bagi seluruh rangkaian biaya menunggu dan biaya pelayanan. Ke depan, hasilnya diteruskan ke "Memeriksa jumlah pelayan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan biaya menunggu dan biaya pelayanan dengan pakem Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa jumlah pelayan secara tepat dalam rangkaian biaya menunggu dan biaya pelayanan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa jumlah pelayan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa jumlah pelayan dalam biaya menunggu dan biaya pelayanan</li>
    <li>Kerangka: Nash tanggapan terbaik dan strategi campuran titik pelana; kerangka kerja terkait: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa jumlah pelayan, dibaca persis dalam pakem cabang Matematika Terapan: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus. Istilah penyusunnya — memeriksa jumlah pelayan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam biaya menunggu dan biaya pelayanan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Nash tanggapan terbaik dan strategi campuran titik pelana. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa jumlah pelayan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa jumlah pelayan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang biaya menunggu dan biaya pelayanan yang memuat memeriksa jumlah pelayan: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi diterapkan pada memeriksa jumlah pelayan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa jumlah pelayan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa jumlah pelayan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini biaya menunggu dan biaya pelayanan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh antrean banyak loket") dan subbab berikutnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh antrean banyak loket" sebagai bekal masuk; tanpa bekal itu, memeriksa jumlah pelayan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan jumlah loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan jumlah loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan jumlah loket secara tepat dalam rangkaian biaya menunggu dan biaya pelayanan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan jumlah loket tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan jumlah loket dalam biaya menunggu dan biaya pelayanan</li>
    <li>Kerangka: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi; dimensi hitung terkait: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan jumlah loket, dibaca persis dalam pakem cabang Matematika Terapan: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa. Unsur istilah yang menyusunnya (menyimpulkan jumlah loket) diurai lebih dulu, sebab kekeliruan pada biaya menunggu dan biaya pelayanan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan jumlah loket.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan jumlah loket, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang biaya menunggu dan biaya pelayanan yang memuat menyimpulkan jumlah loket: diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu diterapkan pada menyimpulkan jumlah loket baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan jumlah loket diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan jumlah loket, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam biaya menunggu dan biaya pelayanan. Ruang subbab sebelumnya ("Memeriksa jumlah pelayan") dan subbab berikutnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa jumlah pelayan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan jumlah loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat biaya antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan jumlah loket ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat biaya antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat biaya antrean secara tepat dalam rangkaian biaya menunggu dan biaya pelayanan. Pada akhir subbab, pembaca sanggup membedakan mencatat biaya antrean dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam biaya menunggu dan biaya pelayanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat biaya antrean dalam biaya menunggu dan biaya pelayanan</li>
    <li>Kerangka: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; kerangka kerja terkait: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat biaya antrean, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Istilah penyusunnya — mencatat biaya antrean — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam biaya menunggu dan biaya pelayanan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat biaya antrean.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat biaya antrean, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang biaya menunggu dan biaya pelayanan yang memuat mencatat biaya antrean: diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu diterapkan pada mencatat biaya antrean baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat biaya antrean diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat biaya antrean, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam biaya menunggu dan biaya pelayanan. Ruang subbab sebelumnya ("Menyimpulkan jumlah loket") dan subbab berikutnya ("Latihan menghitung ukuran antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan jumlah loket" sebagai bekal masuk; tanpa bekal itu, mencatat biaya antrean kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung ukuran antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mencatat biaya antrean ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung ukuran antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung ukuran antrean secara tepat dalam rangkaian biaya menunggu dan biaya pelayanan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menghitung ukuran antrean dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung ukuran antrean dalam biaya menunggu dan biaya pelayanan</li>
    <li>Kerangka: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; dimensi hitung terkait: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menghitung ukuran antrean, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — latihan menghitung ukuran antrean — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di biaya menunggu dan biaya pelayanan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menghitung ukuran antrean.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menghitung ukuran antrean, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang biaya menunggu dan biaya pelayanan yang memuat latihan menghitung ukuran antrean: diketahui dan ditanyakan ditulis lebih dulu, pakem Nash tanggapan terbaik dan strategi campuran titik pelana diterapkan pada latihan menghitung ukuran antrean baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menghitung ukuran antrean diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menghitung ukuran antrean, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam biaya menunggu dan biaya pelayanan. Ruang subbab sebelumnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat biaya antrean" sebagai bekal masuk; tanpa bekal itu, latihan menghitung ukuran antrean kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal biaya menunggu dan biaya pelayanan untuk dipakai pada bab berikutnya, "Jumlah pelayan paling murah". Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menghitung ukuran antrean ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Jumlah pelayan paling murah</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui contoh antrean banyak loket; Memeriksa jumlah pelayan; Menyimpulkan jumlah loket; Mencatat biaya antrean. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan jumlah pelayan paling murah sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh antrean banyak loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh antrean banyak loket secara tepat dalam rangkaian jumlah pelayan paling murah. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh antrean banyak loket — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh antrean banyak loket dalam jumlah pelayan paling murah</li>
    <li>Kerangka: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; dimensi hitung terkait: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh antrean banyak loket dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — contoh antrean banyak loket — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di jumlah pelayan paling murah, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh antrean banyak loket bertumpu pada pakem cabang ini: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh antrean banyak loket dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi jumlah pelayan paling murah diambil kasus yang memuat contoh antrean banyak loket, lalu contoh antrean banyak loket dikerjakan mengikuti pakem Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh antrean banyak loket dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh antrean banyak loket harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam jumlah pelayan paling murah. Ruang subbab berikutnya ("Memeriksa jumlah pelayan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh antrean banyak loket meletakkan bekal bagi seluruh rangkaian jumlah pelayan paling murah. Ke depan, hasilnya diteruskan ke "Memeriksa jumlah pelayan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan jumlah pelayan paling murah dengan pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa jumlah pelayan secara tepat dalam rangkaian jumlah pelayan paling murah. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa jumlah pelayan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa jumlah pelayan dalam jumlah pelayan paling murah</li>
    <li>Kerangka: reliabilitas RBD seri AND paralel redundansi dan Weibull beta; kerangka kerja terkait: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa jumlah pelayan sebagaimana dirumuskan pakem cabang Matematika Terapan: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Pembaca dikenalkan pada kosakata pokoknya — memeriksa jumlah pelayan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di jumlah pelayan paling murah, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa jumlah pelayan diringkas oleh pakem cabang berikut: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa jumlah pelayan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa jumlah pelayan dari awal sampai akhir: rumusan soal, penerapan pakem dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n pada memeriksa jumlah pelayan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa jumlah pelayan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa jumlah pelayan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam jumlah pelayan paling murah. Ruang subbab sebelumnya ("Contoh antrean banyak loket") dan subbab berikutnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh antrean banyak loket" sebagai bekal masuk; tanpa bekal itu, memeriksa jumlah pelayan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan jumlah loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa jumlah pelayan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan jumlah loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan jumlah loket secara tepat dalam rangkaian jumlah pelayan paling murah. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan jumlah loket tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan jumlah loket dalam jumlah pelayan paling murah</li>
    <li>Kerangka: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; dimensi hitung terkait: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan jumlah loket dipahami mengikuti pakem cabang Matematika Terapan — CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop. Unsur istilah yang menyusunnya (menyimpulkan jumlah loket) diurai lebih dulu, sebab kekeliruan pada jumlah pelayan paling murah umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan jumlah loket bertumpu pada pakem cabang ini: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan jumlah loket dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi jumlah pelayan paling murah diambil kasus yang memuat menyimpulkan jumlah loket, lalu menyimpulkan jumlah loket dikerjakan mengikuti pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan jumlah loket dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan jumlah loket harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini jumlah pelayan paling murah dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa jumlah pelayan") dan subbab berikutnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa jumlah pelayan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan jumlah loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat biaya antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan jumlah pelayan paling murah dengan pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat biaya antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat biaya antrean secara tepat dalam rangkaian jumlah pelayan paling murah. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat biaya antrean — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat biaya antrean dalam jumlah pelayan paling murah</li>
    <li>Kerangka: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n; kerangka kerja terkait: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat biaya antrean sebagaimana dirumuskan pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Istilah penyusunnya — mencatat biaya antrean — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam jumlah pelayan paling murah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat biaya antrean diringkas oleh pakem cabang berikut: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat biaya antrean pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat biaya antrean dari awal sampai akhir: rumusan soal, penerapan pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop pada mencatat biaya antrean, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat biaya antrean yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat biaya antrean dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini jumlah pelayan paling murah dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan jumlah loket") dan subbab berikutnya ("Latihan menghitung ukuran antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan jumlah loket" sebagai bekal masuk; tanpa bekal itu, mencatat biaya antrean kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung ukuran antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat biaya antrean sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung ukuran antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung ukuran antrean secara tepat dalam rangkaian jumlah pelayan paling murah. Pada akhir subbab, pembaca sanggup membedakan latihan menghitung ukuran antrean dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam jumlah pelayan paling murah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung ukuran antrean dalam jumlah pelayan paling murah</li>
    <li>Kerangka: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop; dimensi hitung terkait: Nash tanggapan terbaik dan strategi campuran titik pelana</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menghitung ukuran antrean sebagaimana dirumuskan pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (latihan menghitung ukuran antrean) diurai lebih dulu, sebab kekeliruan pada jumlah pelayan paling murah umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menghitung ukuran antrean diringkas oleh pakem cabang berikut: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menghitung ukuran antrean pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menghitung ukuran antrean dari awal sampai akhir: rumusan soal, penerapan pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop pada latihan menghitung ukuran antrean, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menghitung ukuran antrean yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menghitung ukuran antrean dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam jumlah pelayan paling murah. Ruang subbab sebelumnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat biaya antrean" sebagai bekal masuk; tanpa bekal itu, latihan menghitung ukuran antrean kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal jumlah pelayan paling murah untuk dipakai pada bab berikutnya, "Tabel perbandingan jumlah pelayan". Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menghitung ukuran antrean sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menghitung ukuran antrean rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam jumlah pelayan paling murah. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel perbandingan jumlah pelayan</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui kolom jumlah pelayan; Kolom waktu tunggu dan biaya; Contoh pengisian; Memeriksa selisih biaya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tabel perbandingan jumlah pelayan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kolom jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom jumlah pelayan secara tepat dalam rangkaian tabel perbandingan jumlah pelayan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kolom jumlah pelayan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom jumlah pelayan dalam tabel perbandingan jumlah pelayan</li>
    <li>Kerangka: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W; dimensi hitung terkait: Nash tanggapan terbaik dan strategi campuran titik pelana</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kolom jumlah pelayan dipahami mengikuti pakem cabang Matematika Terapan — Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa. Pembaca dikenalkan pada kosakata pokoknya — kolom jumlah pelayan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel perbandingan jumlah pelayan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kolom jumlah pelayan bertumpu pada pakem cabang ini: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kolom jumlah pelayan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tabel perbandingan jumlah pelayan diambil kasus yang memuat kolom jumlah pelayan, lalu kolom jumlah pelayan dikerjakan mengikuti pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kolom jumlah pelayan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kolom jumlah pelayan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel perbandingan jumlah pelayan. Ruang subbab berikutnya ("Kolom waktu tunggu dan biaya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kolom jumlah pelayan meletakkan bekal bagi seluruh rangkaian tabel perbandingan jumlah pelayan. Ke depan, hasilnya diteruskan ke "Kolom waktu tunggu dan biaya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan tabel perbandingan jumlah pelayan dengan pakem dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Kolom waktu tunggu dan biaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom waktu tunggu dan biaya secara tepat dalam rangkaian tabel perbandingan jumlah pelayan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kolom waktu tunggu — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom waktu tunggu dalam tabel perbandingan jumlah pelayan</li>
    <li>Pokok biaya pada subbab ini</li>
    <li>Kerangka: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV; kerangka kerja terkait: Nash tanggapan terbaik dan strategi campuran titik pelana</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kolom waktu tunggu dan biaya dipahami mengikuti pakem cabang Matematika Terapan — reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Pembaca dikenalkan pada kosakata pokoknya — kolom waktu tunggu; biaya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel perbandingan jumlah pelayan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kolom waktu tunggu dan biaya bertumpu pada pakem cabang ini: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kolom waktu tunggu dan biaya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tabel perbandingan jumlah pelayan diambil kasus yang memuat kolom waktu tunggu, lalu kolom waktu tunggu dan biaya dikerjakan mengikuti pakem dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kolom waktu tunggu dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kolom waktu tunggu dan biaya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel perbandingan jumlah pelayan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Kolom jumlah pelayan") dan subbab berikutnya ("Contoh pengisian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom jumlah pelayan" sebagai bekal masuk; tanpa bekal itu, kolom waktu tunggu dan biaya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh pengisian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan tabel perbandingan jumlah pelayan dengan pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pengisian secara tepat dalam rangkaian tabel perbandingan jumlah pelayan. Pada akhir subbab, pembaca sanggup membedakan contoh pengisian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel perbandingan jumlah pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pengisian dalam tabel perbandingan jumlah pelayan</li>
    <li>Kerangka: Nash tanggapan terbaik dan strategi campuran titik pelana; dimensi hitung terkait: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh pengisian dipahami mengikuti pakem cabang Matematika Terapan — Nash tanggapan terbaik dan strategi campuran titik pelana. Istilah penyusunnya — contoh pengisian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tabel perbandingan jumlah pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh pengisian bertumpu pada pakem cabang ini: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh pengisian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tabel perbandingan jumlah pelayan diambil kasus yang memuat contoh pengisian, lalu contoh pengisian dikerjakan mengikuti pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh pengisian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh pengisian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel perbandingan jumlah pelayan. Ruang subbab sebelumnya ("Kolom waktu tunggu dan biaya") dan subbab berikutnya ("Memeriksa selisih biaya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom waktu tunggu dan biaya" sebagai bekal masuk; tanpa bekal itu, contoh pengisian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa selisih biaya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan tabel perbandingan jumlah pelayan dengan pakem antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh pengisian, kekeliruan khas pembaca adalah tertukar antara contoh pengisian dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa selisih biaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa selisih biaya secara tepat dalam rangkaian tabel perbandingan jumlah pelayan. Pada akhir subbab, pembaca sanggup membedakan memeriksa selisih biaya dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel perbandingan jumlah pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa selisih biaya dalam tabel perbandingan jumlah pelayan</li>
    <li>Kerangka: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi; kerangka kerja terkait: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa selisih biaya dipahami mengikuti pakem cabang Matematika Terapan — dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Unsur istilah yang menyusunnya (memeriksa selisih biaya) diurai lebih dulu, sebab kekeliruan pada tabel perbandingan jumlah pelayan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa selisih biaya bertumpu pada pakem cabang ini: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa selisih biaya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tabel perbandingan jumlah pelayan diambil kasus yang memuat memeriksa selisih biaya, lalu memeriksa selisih biaya dikerjakan mengikuti pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa selisih biaya dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa selisih biaya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel perbandingan jumlah pelayan. Ruang subbab sebelumnya ("Contoh pengisian") dan subbab berikutnya ("Memeriksa jumlah pelayan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pengisian" sebagai bekal masuk; tanpa bekal itu, memeriksa selisih biaya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa jumlah pelayan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan tabel perbandingan jumlah pelayan dengan pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa jumlah pelayan secara tepat dalam rangkaian tabel perbandingan jumlah pelayan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa jumlah pelayan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa jumlah pelayan dalam tabel perbandingan jumlah pelayan</li>
    <li>Kerangka: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; dimensi hitung terkait: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa jumlah pelayan, dibaca persis dalam pakem cabang Matematika Terapan: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi. Istilah penyusunnya — memeriksa jumlah pelayan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tabel perbandingan jumlah pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa jumlah pelayan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa jumlah pelayan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel perbandingan jumlah pelayan yang memuat memeriksa jumlah pelayan: diketahui dan ditanyakan ditulis lebih dulu, pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop diterapkan pada memeriksa jumlah pelayan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa jumlah pelayan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa jumlah pelayan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tabel perbandingan jumlah pelayan. Ruang subbab sebelumnya ("Memeriksa selisih biaya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa selisih biaya" sebagai bekal masuk; tanpa bekal itu, memeriksa jumlah pelayan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal tabel perbandingan jumlah pelayan untuk dipakai pada bab berikutnya, "Kesalahan umum banyak pelayan". Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum banyak pelayan</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui memakai rumus satu pelayan; Lupa syarat kestabilan; Salah menghitung biaya tunggu; Cara memperbaiki. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kesalahan umum banyak pelayan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Memakai rumus satu pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memakai rumus satu pelayan secara tepat dalam rangkaian kesalahan umum banyak pelayan. Pada akhir subbab, pembaca sanggup membedakan memakai rumus satu pelayan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan umum banyak pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memakai rumus satu pelayan dalam kesalahan umum banyak pelayan</li>
    <li>Kerangka: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; dimensi hitung terkait: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memakai rumus satu pelayan dipahami mengikuti pakem cabang Matematika Terapan — dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Pembaca dikenalkan pada kosakata pokoknya — memakai rumus satu pelayan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum banyak pelayan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memakai rumus satu pelayan bertumpu pada pakem cabang ini: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memakai rumus satu pelayan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum banyak pelayan diambil kasus yang memuat memakai rumus satu pelayan, lalu memakai rumus satu pelayan dikerjakan mengikuti pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memakai rumus satu pelayan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memakai rumus satu pelayan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum banyak pelayan. Ruang subbab berikutnya ("Lupa syarat kestabilan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, memakai rumus satu pelayan meletakkan bekal bagi seluruh rangkaian kesalahan umum banyak pelayan. Ke depan, hasilnya diteruskan ke "Lupa syarat kestabilan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan kesalahan umum banyak pelayan dengan pakem Nash tanggapan terbaik dan strategi campuran titik pelana; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memakai rumus satu pelayan, kekeliruan khas pembaca adalah tertukar antara memakai rumus satu pelayan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Lupa syarat kestabilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lupa syarat kestabilan secara tepat dalam rangkaian kesalahan umum banyak pelayan. Pada akhir subbab, pembaca sanggup membedakan lupa syarat kestabilan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan umum banyak pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok lupa syarat kestabilan dalam kesalahan umum banyak pelayan</li>
    <li>Kerangka: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; kerangka kerja terkait: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lupa syarat kestabilan sebagaimana dirumuskan pakem cabang Matematika Terapan: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu. Istilah penyusunnya — lupa syarat kestabilan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum banyak pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lupa syarat kestabilan diringkas oleh pakem cabang berikut: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lupa syarat kestabilan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lupa syarat kestabilan dari awal sampai akhir: rumusan soal, penerapan pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi pada lupa syarat kestabilan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lupa syarat kestabilan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lupa syarat kestabilan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum banyak pelayan. Ruang subbab sebelumnya ("Memakai rumus satu pelayan") dan subbab berikutnya ("Salah menghitung biaya tunggu") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memakai rumus satu pelayan" sebagai bekal masuk; tanpa bekal itu, lupa syarat kestabilan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah menghitung biaya tunggu", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lupa syarat kestabilan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada lupa syarat kestabilan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kesalahan umum banyak pelayan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah menghitung biaya tunggu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan salah menghitung biaya tunggu secara tepat dalam rangkaian kesalahan umum banyak pelayan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai salah menghitung biaya tunggu — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah menghitung biaya tunggu dalam kesalahan umum banyak pelayan</li>
    <li>Kerangka: reliabilitas RBD seri AND paralel redundansi dan Weibull beta; dimensi hitung terkait: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah salah menghitung biaya tunggu, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Istilah penyusunnya — salah menghitung biaya tunggu — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum banyak pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks salah menghitung biaya tunggu.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada salah menghitung biaya tunggu, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum banyak pelayan yang memuat salah menghitung biaya tunggu: diketahui dan ditanyakan ditulis lebih dulu, pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta diterapkan pada salah menghitung biaya tunggu baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada salah menghitung biaya tunggu diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada salah menghitung biaya tunggu, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum banyak pelayan. Ruang subbab sebelumnya ("Lupa syarat kestabilan") dan subbab berikutnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Lupa syarat kestabilan" sebagai bekal masuk; tanpa bekal itu, salah menghitung biaya tunggu kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Cara memperbaiki", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada salah menghitung biaya tunggu ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara memperbaiki secara tepat dalam rangkaian kesalahan umum banyak pelayan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cara memperbaiki — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok cara memperbaiki dalam kesalahan umum banyak pelayan</li>
    <li>Kerangka: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; kerangka kerja terkait: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cara memperbaiki dipahami mengikuti pakem cabang Matematika Terapan — Nash tanggapan terbaik dan strategi campuran titik pelana. Istilah penyusunnya — cara memperbaiki — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum banyak pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cara memperbaiki bertumpu pada pakem cabang ini: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cara memperbaiki dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum banyak pelayan diambil kasus yang memuat cara memperbaiki, lalu cara memperbaiki dikerjakan mengikuti pakem antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cara memperbaiki dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cara memperbaiki harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum banyak pelayan. Ruang subbab sebelumnya ("Salah menghitung biaya tunggu") dan subbab berikutnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah menghitung biaya tunggu" sebagai bekal masuk; tanpa bekal itu, cara memperbaiki kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat biaya antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan kesalahan umum banyak pelayan dengan pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada cara memperbaiki, kekeliruan khas pembaca adalah tertukar antara cara memperbaiki dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat biaya antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat biaya antrean secara tepat dalam rangkaian kesalahan umum banyak pelayan. Pada akhir subbab, pembaca sanggup membedakan mencatat biaya antrean dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan umum banyak pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat biaya antrean dalam kesalahan umum banyak pelayan</li>
    <li>Kerangka: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n; dimensi hitung terkait: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat biaya antrean dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Istilah penyusunnya — mencatat biaya antrean — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum banyak pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat biaya antrean bertumpu pada pakem cabang ini: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat biaya antrean dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum banyak pelayan diambil kasus yang memuat mencatat biaya antrean, lalu mencatat biaya antrean dikerjakan mengikuti pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat biaya antrean dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat biaya antrean harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum banyak pelayan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Cara memperbaiki" sebagai bekal masuk; tanpa bekal itu, mencatat biaya antrean kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kesalahan umum banyak pelayan untuk dipakai pada bab berikutnya, "Latihan dua pelayan". Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan kesalahan umum banyak pelayan dengan pakem Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat biaya antrean, kekeliruan khas pembaca adalah tertukar antara mencatat biaya antrean dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan dua pelayan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui soal bank; Soal loket; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan dua pelayan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal bank</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal bank secara tepat dalam rangkaian latihan dua pelayan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal bank dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal bank dalam latihan dua pelayan</li>
    <li>Kerangka: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop; dimensi hitung terkait: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal bank, dibaca persis dalam pakem cabang Matematika Terapan: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Pembaca dikenalkan pada kosakata pokoknya — soal bank — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan dua pelayan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal bank.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal bank, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan dua pelayan yang memuat soal bank: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi diterapkan pada soal bank baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal bank diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal bank, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan dua pelayan. Ruang subbab berikutnya ("Soal loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal bank meletakkan bekal bagi seluruh rangkaian latihan dua pelayan. Ke depan, hasilnya diteruskan ke "Soal loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Soal loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal loket secara tepat dalam rangkaian latihan dua pelayan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal loket — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal loket dalam latihan dua pelayan</li>
    <li>Kerangka: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W; kerangka kerja terkait: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal loket, dibaca persis dalam pakem cabang Matematika Terapan: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus. Unsur istilah yang menyusunnya (soal loket) diurai lebih dulu, sebab kekeliruan pada latihan dua pelayan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal loket.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal loket, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan dua pelayan yang memuat soal loket: diketahui dan ditanyakan ditulis lebih dulu, pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV diterapkan pada soal loket baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal loket diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal loket, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan dua pelayan. Ruang subbab sebelumnya ("Soal bank") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal bank" sebagai bekal masuk; tanpa bekal itu, soal loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem Nash tanggapan terbaik dan strategi campuran titik pelana dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan dua pelayan. Pada akhir subbab, pembaca sanggup membedakan soal campuran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan dua pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan dua pelayan</li>
    <li>Kerangka: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV; dimensi hitung terkait: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti soal campuran sebagaimana dirumuskan pakem cabang Matematika Terapan: Nash tanggapan terbaik dan strategi campuran titik pelana. Istilah penyusunnya — soal campuran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan dua pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur soal campuran diringkas oleh pakem cabang berikut: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi soal campuran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus soal campuran dari awal sampai akhir: rumusan soal, penerapan pakem dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n pada soal campuran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data soal campuran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang soal campuran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan dua pelayan. Ruang subbab sebelumnya ("Soal loket") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal loket" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil soal campuran sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada soal campuran rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan dua pelayan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan dua pelayan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pembahasan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan dua pelayan</li>
    <li>Kerangka: Nash tanggapan terbaik dan strategi campuran titik pelana; kerangka kerja terkait: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pembahasan, dibaca persis dalam pakem cabang Matematika Terapan: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Istilah penyusunnya — pembahasan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan dua pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pembahasan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pembahasan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan dua pelayan yang memuat pembahasan: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi diterapkan pada pembahasan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pembahasan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pembahasan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan dua pelayan. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Latihan menghitung ukuran antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung ukuran antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pembahasan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung ukuran antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung ukuran antrean secara tepat dalam rangkaian latihan dua pelayan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menghitung ukuran antrean — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung ukuran antrean dalam latihan dua pelayan</li>
    <li>Kerangka: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi; dimensi hitung terkait: reliabilitas RBD seri AND paralel redundansi dan Weibull beta</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menghitung ukuran antrean, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Istilah penyusunnya — latihan menghitung ukuran antrean — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan dua pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menghitung ukuran antrean.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menghitung ukuran antrean, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan dua pelayan yang memuat latihan menghitung ukuran antrean: diketahui dan ditanyakan ditulis lebih dulu, pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop diterapkan pada latihan menghitung ukuran antrean baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menghitung ukuran antrean diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menghitung ukuran antrean, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan dua pelayan. Ruang subbab sebelumnya ("Pembahasan") dan subbab berikutnya ("Memeriksa jumlah pelayan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, latihan menghitung ukuran antrean kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa jumlah pelayan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menghitung ukuran antrean ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa jumlah pelayan secara tepat dalam rangkaian latihan dua pelayan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa jumlah pelayan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa jumlah pelayan dalam latihan dua pelayan</li>
    <li>Kerangka: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; kerangka kerja terkait: reliabilitas RBD seri AND paralel redundansi dan Weibull beta</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa jumlah pelayan dipahami mengikuti pakem cabang Matematika Terapan — EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV. Istilah penyusunnya — memeriksa jumlah pelayan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan dua pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa jumlah pelayan bertumpu pada pakem cabang ini: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa jumlah pelayan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan dua pelayan diambil kasus yang memuat memeriksa jumlah pelayan, lalu memeriksa jumlah pelayan dikerjakan mengikuti pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa jumlah pelayan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa jumlah pelayan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan dua pelayan. Ruang subbab sebelumnya ("Latihan menghitung ukuran antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menghitung ukuran antrean" sebagai bekal masuk; tanpa bekal itu, memeriksa jumlah pelayan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan dua pelayan untuk dipakai pada bab berikutnya, "Latihan tiga pelayan". Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan latihan dua pelayan dengan pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan tiga pelayan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui soal bank; Soal loket; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan tiga pelayan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal bank</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal bank secara tepat dalam rangkaian latihan tiga pelayan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok soal bank tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal bank dalam latihan tiga pelayan</li>
    <li>Kerangka: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; dimensi hitung terkait: reliabilitas RBD seri AND paralel redundansi dan Weibull beta</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti soal bank sebagaimana dirumuskan pakem cabang Matematika Terapan: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV. Unsur istilah yang menyusunnya (soal bank) diurai lebih dulu, sebab kekeliruan pada latihan tiga pelayan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur soal bank diringkas oleh pakem cabang berikut: Nash tanggapan terbaik dan strategi campuran titik pelana. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi soal bank pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus soal bank dari awal sampai akhir: rumusan soal, penerapan pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu pada soal bank, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data soal bank yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang soal bank dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan tiga pelayan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Soal loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal bank meletakkan bekal bagi seluruh rangkaian latihan tiga pelayan. Ke depan, hasilnya diteruskan ke "Soal loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil soal bank sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Soal loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal loket secara tepat dalam rangkaian latihan tiga pelayan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal loket dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal loket dalam latihan tiga pelayan</li>
    <li>Kerangka: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; kerangka kerja terkait: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti soal loket sebagaimana dirumuskan pakem cabang Matematika Terapan: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus. Istilah penyusunnya — soal loket — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan tiga pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur soal loket diringkas oleh pakem cabang berikut: Nash tanggapan terbaik dan strategi campuran titik pelana. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi soal loket pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus soal loket dari awal sampai akhir: rumusan soal, penerapan pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu pada soal loket, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data soal loket yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang soal loket dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan tiga pelayan. Ruang subbab sebelumnya ("Soal bank") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal bank" sebagai bekal masuk; tanpa bekal itu, soal loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil soal loket sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan tiga pelayan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal campuran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan tiga pelayan</li>
    <li>Kerangka: reliabilitas RBD seri AND paralel redundansi dan Weibull beta; dimensi hitung terkait: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti soal campuran sebagaimana dirumuskan pakem cabang Matematika Terapan: Nash tanggapan terbaik dan strategi campuran titik pelana. Unsur istilah yang menyusunnya (soal campuran) diurai lebih dulu, sebab kekeliruan pada latihan tiga pelayan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur soal campuran diringkas oleh pakem cabang berikut: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi soal campuran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus soal campuran dari awal sampai akhir: rumusan soal, penerapan pakem antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W pada soal campuran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data soal campuran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang soal campuran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan tiga pelayan. Ruang subbab sebelumnya ("Soal loket") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal loket" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil soal campuran sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan tiga pelayan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pembahasan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan tiga pelayan</li>
    <li>Kerangka: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; kerangka kerja terkait: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pembahasan dipahami mengikuti pakem cabang Matematika Terapan — siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi. Istilah penyusunnya — pembahasan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan tiga pelayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pembahasan bertumpu pada pakem cabang ini: Nash tanggapan terbaik dan strategi campuran titik pelana. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pembahasan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan tiga pelayan diambil kasus yang memuat pembahasan, lalu pembahasan dikerjakan mengikuti pakem dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pembahasan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pembahasan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan tiga pelayan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Memeriksa jumlah pelayan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa jumlah pelayan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan latihan tiga pelayan dengan pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa jumlah pelayan secara tepat dalam rangkaian latihan tiga pelayan. Pada akhir subbab, pembaca sanggup membedakan memeriksa jumlah pelayan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan tiga pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa jumlah pelayan dalam latihan tiga pelayan</li>
    <li>Kerangka: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n; dimensi hitung terkait: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa jumlah pelayan sebagaimana dirumuskan pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (memeriksa jumlah pelayan) diurai lebih dulu, sebab kekeliruan pada latihan tiga pelayan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa jumlah pelayan diringkas oleh pakem cabang berikut: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa jumlah pelayan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa jumlah pelayan dari awal sampai akhir: rumusan soal, penerapan pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi pada memeriksa jumlah pelayan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa jumlah pelayan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa jumlah pelayan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan tiga pelayan. Ruang subbab sebelumnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, memeriksa jumlah pelayan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan tiga pelayan untuk dipakai pada bab berikutnya, "Soal cerita kasir pasar swalayan". Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa jumlah pelayan sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita kasir pasar swalayan</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui membaca data; Menghitung; Membandingkan; Menyimpulkan jumlah loket. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan soal cerita kasir pasar swalayan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca data secara tepat dalam rangkaian soal cerita kasir pasar swalayan. Pada akhir subbab, pembaca sanggup membedakan membaca data dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita kasir pasar swalayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data dalam soal cerita kasir pasar swalayan</li>
    <li>Kerangka: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop; dimensi hitung terkait: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah membaca data, dibaca persis dalam pakem cabang Matematika Terapan: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu. Istilah penyusunnya — membaca data — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita kasir pasar swalayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks membaca data.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada membaca data, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita kasir pasar swalayan yang memuat membaca data: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n diterapkan pada membaca data baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada membaca data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada membaca data, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita kasir pasar swalayan. Ruang subbab berikutnya ("Menghitung") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca data meletakkan bekal bagi seluruh rangkaian soal cerita kasir pasar swalayan. Ke depan, hasilnya diteruskan ke "Menghitung", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung secara tepat dalam rangkaian soal cerita kasir pasar swalayan. Pada akhir subbab, pembaca sanggup membedakan menghitung dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita kasir pasar swalayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghitung dalam soal cerita kasir pasar swalayan</li>
    <li>Kerangka: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W; kerangka kerja terkait: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menghitung sebagaimana dirumuskan pakem cabang Matematika Terapan: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu. Unsur istilah yang menyusunnya (menghitung) diurai lebih dulu, sebab kekeliruan pada soal cerita kasir pasar swalayan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menghitung diringkas oleh pakem cabang berikut: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menghitung pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menghitung dari awal sampai akhir: rumusan soal, penerapan pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop pada menghitung, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menghitung yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menghitung dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita kasir pasar swalayan. Ruang subbab sebelumnya ("Membaca data") dan subbab berikutnya ("Membandingkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca data" sebagai bekal masuk; tanpa bekal itu, menghitung kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Membandingkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menghitung sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menghitung rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam soal cerita kasir pasar swalayan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membandingkan secara tepat dalam rangkaian soal cerita kasir pasar swalayan. Pada akhir subbab, pembaca sanggup membedakan membandingkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita kasir pasar swalayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membandingkan dalam soal cerita kasir pasar swalayan</li>
    <li>Kerangka: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV; dimensi hitung terkait: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah membandingkan, dibaca persis dalam pakem cabang Matematika Terapan: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa. Istilah penyusunnya — membandingkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita kasir pasar swalayan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks membandingkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada membandingkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita kasir pasar swalayan yang memuat membandingkan: diketahui dan ditanyakan ditulis lebih dulu, pakem Nash tanggapan terbaik dan strategi campuran titik pelana diterapkan pada membandingkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada membandingkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada membandingkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita kasir pasar swalayan. Ruang subbab sebelumnya ("Menghitung") dan subbab berikutnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menghitung" sebagai bekal masuk; tanpa bekal itu, membandingkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan jumlah loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada membandingkan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (program linier titik pojok, infeasible-unbounded, simpleks slack-surplus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan jumlah loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan jumlah loket secara tepat dalam rangkaian soal cerita kasir pasar swalayan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan jumlah loket dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan jumlah loket dalam soal cerita kasir pasar swalayan</li>
    <li>Kerangka: Nash tanggapan terbaik dan strategi campuran titik pelana; kerangka kerja terkait: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan jumlah loket, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (menyimpulkan jumlah loket) diurai lebih dulu, sebab kekeliruan pada soal cerita kasir pasar swalayan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Nash tanggapan terbaik dan strategi campuran titik pelana. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan jumlah loket.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan jumlah loket, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita kasir pasar swalayan yang memuat menyimpulkan jumlah loket: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi diterapkan pada menyimpulkan jumlah loket baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan jumlah loket diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan jumlah loket, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita kasir pasar swalayan. Ruang subbab sebelumnya ("Membandingkan") dan subbab berikutnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membandingkan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan jumlah loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat biaya antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat biaya antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat biaya antrean secara tepat dalam rangkaian soal cerita kasir pasar swalayan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat biaya antrean — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat biaya antrean dalam soal cerita kasir pasar swalayan</li>
    <li>Kerangka: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi; dimensi hitung terkait: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat biaya antrean, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — mencatat biaya antrean — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita kasir pasar swalayan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat biaya antrean.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat biaya antrean, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita kasir pasar swalayan yang memuat mencatat biaya antrean: diketahui dan ditanyakan ditulis lebih dulu, pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop diterapkan pada mencatat biaya antrean baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat biaya antrean diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat biaya antrean, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita kasir pasar swalayan. Ruang subbab sebelumnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan jumlah loket" sebagai bekal masuk; tanpa bekal itu, mencatat biaya antrean kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal soal cerita kasir pasar swalayan untuk dipakai pada bab berikutnya, "Menaksir jumlah kasir". Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem Nash tanggapan terbaik dan strategi campuran titik pelana dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir jumlah kasir</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui contoh satu lawan dua loket; Memeriksa kewajaran; Menyimpulkan jumlah loket; Mencatat biaya antrean. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan menaksir jumlah kasir sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh satu lawan dua loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh satu lawan dua loket secara tepat dalam rangkaian menaksir jumlah kasir. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh satu lawan dua loket tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh satu lawan dua loket dalam menaksir jumlah kasir</li>
    <li>Kerangka: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; dimensi hitung terkait: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh satu lawan dua loket sebagaimana dirumuskan pakem cabang Matematika Terapan: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa. Istilah penyusunnya — contoh satu lawan dua loket — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menaksir jumlah kasir. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh satu lawan dua loket diringkas oleh pakem cabang berikut: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh satu lawan dua loket pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh satu lawan dua loket dari awal sampai akhir: rumusan soal, penerapan pakem Nash tanggapan terbaik dan strategi campuran titik pelana pada contoh satu lawan dua loket, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh satu lawan dua loket yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh satu lawan dua loket dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir jumlah kasir dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa kewajaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh satu lawan dua loket meletakkan bekal bagi seluruh rangkaian menaksir jumlah kasir. Ke depan, hasilnya diteruskan ke "Memeriksa kewajaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh satu lawan dua loket sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh satu lawan dua loket rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam menaksir jumlah kasir. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kewajaran secara tepat dalam rangkaian menaksir jumlah kasir. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kewajaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kewajaran dalam menaksir jumlah kasir</li>
    <li>Kerangka: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; kerangka kerja terkait: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kewajaran, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kewajaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir jumlah kasir, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kewajaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kewajaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir jumlah kasir yang memuat memeriksa kewajaran: diketahui dan ditanyakan ditulis lebih dulu, pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus diterapkan pada memeriksa kewajaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kewajaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kewajaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir jumlah kasir dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh satu lawan dua loket") dan subbab berikutnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh satu lawan dua loket" sebagai bekal masuk; tanpa bekal itu, memeriksa kewajaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan jumlah loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem Nash tanggapan terbaik dan strategi campuran titik pelana dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan jumlah loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan jumlah loket secara tepat dalam rangkaian menaksir jumlah kasir. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan jumlah loket — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan jumlah loket dalam menaksir jumlah kasir</li>
    <li>Kerangka: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; dimensi hitung terkait: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan jumlah loket sebagaimana dirumuskan pakem cabang Matematika Terapan: Nash tanggapan terbaik dan strategi campuran titik pelana. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan jumlah loket — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir jumlah kasir, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan jumlah loket diringkas oleh pakem cabang berikut: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan jumlah loket pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan jumlah loket dari awal sampai akhir: rumusan soal, penerapan pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta pada menyimpulkan jumlah loket, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan jumlah loket yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan jumlah loket dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir jumlah kasir dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa kewajaran") dan subbab berikutnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa kewajaran" sebagai bekal masuk; tanpa bekal itu, menyimpulkan jumlah loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat biaya antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan jumlah loket sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat biaya antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat biaya antrean secara tepat dalam rangkaian menaksir jumlah kasir. Pada akhir subbab, pembaca sanggup membedakan mencatat biaya antrean dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menaksir jumlah kasir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat biaya antrean dalam menaksir jumlah kasir</li>
    <li>Kerangka: reliabilitas RBD seri AND paralel redundansi dan Weibull beta; kerangka kerja terkait: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat biaya antrean dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (mencatat biaya antrean) diurai lebih dulu, sebab kekeliruan pada menaksir jumlah kasir umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat biaya antrean bertumpu pada pakem cabang ini: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat biaya antrean dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir jumlah kasir diambil kasus yang memuat mencatat biaya antrean, lalu mencatat biaya antrean dikerjakan mengikuti pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat biaya antrean dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat biaya antrean harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir jumlah kasir. Ruang subbab sebelumnya ("Menyimpulkan jumlah loket") dan subbab berikutnya ("Latihan menghitung ukuran antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan jumlah loket" sebagai bekal masuk; tanpa bekal itu, mencatat biaya antrean kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung ukuran antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan menaksir jumlah kasir dengan pakem Nash tanggapan terbaik dan strategi campuran titik pelana; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung ukuran antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung ukuran antrean secara tepat dalam rangkaian menaksir jumlah kasir. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menghitung ukuran antrean dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung ukuran antrean dalam menaksir jumlah kasir</li>
    <li>Kerangka: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; dimensi hitung terkait: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menghitung ukuran antrean sebagaimana dirumuskan pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (latihan menghitung ukuran antrean) diurai lebih dulu, sebab kekeliruan pada menaksir jumlah kasir umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menghitung ukuran antrean diringkas oleh pakem cabang berikut: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menghitung ukuran antrean pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menghitung ukuran antrean dari awal sampai akhir: rumusan soal, penerapan pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop pada latihan menghitung ukuran antrean, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menghitung ukuran antrean yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menghitung ukuran antrean dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir jumlah kasir. Ruang subbab sebelumnya ("Mencatat biaya antrean") dan subbab berikutnya ("Memeriksa jumlah pelayan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat biaya antrean" sebagai bekal masuk; tanpa bekal itu, latihan menghitung ukuran antrean kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa jumlah pelayan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem Nash tanggapan terbaik dan strategi campuran titik pelana; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menghitung ukuran antrean sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menghitung ukuran antrean rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam menaksir jumlah kasir. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa jumlah pelayan secara tepat dalam rangkaian menaksir jumlah kasir. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa jumlah pelayan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa jumlah pelayan dalam menaksir jumlah kasir</li>
    <li>Kerangka: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n; kerangka kerja terkait: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa jumlah pelayan sebagaimana dirumuskan pakem cabang Matematika Terapan: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi. Unsur istilah yang menyusunnya (memeriksa jumlah pelayan) diurai lebih dulu, sebab kekeliruan pada menaksir jumlah kasir umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa jumlah pelayan diringkas oleh pakem cabang berikut: dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa jumlah pelayan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa jumlah pelayan dari awal sampai akhir: rumusan soal, penerapan pakem antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W pada memeriksa jumlah pelayan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa jumlah pelayan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa jumlah pelayan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir jumlah kasir dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menghitung ukuran antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menghitung ukuran antrean" sebagai bekal masuk; tanpa bekal itu, memeriksa jumlah pelayan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal menaksir jumlah kasir untuk dipakai pada bab berikutnya, "Antrean dan jadwal shift". Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa jumlah pelayan sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Antrean dan jadwal shift</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui contoh antrean banyak loket; Memeriksa jumlah pelayan; Menyimpulkan jumlah loket; Mencatat biaya antrean. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan antrean dan jadwal shift sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh antrean banyak loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh antrean banyak loket secara tepat dalam rangkaian antrean dan jadwal shift. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh antrean banyak loket — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh antrean banyak loket dalam antrean dan jadwal shift</li>
    <li>Kerangka: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop; dimensi hitung terkait: Nash tanggapan terbaik dan strategi campuran titik pelana</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh antrean banyak loket, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — contoh antrean banyak loket — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di antrean dan jadwal shift, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh antrean banyak loket.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh antrean banyak loket, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang antrean dan jadwal shift yang memuat contoh antrean banyak loket: diketahui dan ditanyakan ditulis lebih dulu, pakem Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa diterapkan pada contoh antrean banyak loket baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh antrean banyak loket diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh antrean banyak loket, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam antrean dan jadwal shift. Ruang subbab berikutnya ("Memeriksa jumlah pelayan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh antrean banyak loket meletakkan bekal bagi seluruh rangkaian antrean dan jadwal shift. Ke depan, hasilnya diteruskan ke "Memeriksa jumlah pelayan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem Nash tanggapan terbaik dan strategi campuran titik pelana dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa jumlah pelayan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa jumlah pelayan secara tepat dalam rangkaian antrean dan jadwal shift. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa jumlah pelayan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa jumlah pelayan dalam antrean dan jadwal shift</li>
    <li>Kerangka: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W; kerangka kerja terkait: Nash tanggapan terbaik dan strategi campuran titik pelana</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa jumlah pelayan dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Pembaca dikenalkan pada kosakata pokoknya — memeriksa jumlah pelayan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di antrean dan jadwal shift, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa jumlah pelayan bertumpu pada pakem cabang ini: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa jumlah pelayan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi antrean dan jadwal shift diambil kasus yang memuat memeriksa jumlah pelayan, lalu memeriksa jumlah pelayan dikerjakan mengikuti pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa jumlah pelayan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa jumlah pelayan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam antrean dan jadwal shift. Ruang subbab sebelumnya ("Contoh antrean banyak loket") dan subbab berikutnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh antrean banyak loket" sebagai bekal masuk; tanpa bekal itu, memeriksa jumlah pelayan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan jumlah loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan antrean dan jadwal shift dengan pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa jumlah pelayan, kekeliruan khas pembaca adalah tertukar antara memeriksa jumlah pelayan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan jumlah loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan jumlah loket secara tepat dalam rangkaian antrean dan jadwal shift. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan jumlah loket tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan jumlah loket dalam antrean dan jadwal shift</li>
    <li>Kerangka: EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV; dimensi hitung terkait: Nash tanggapan terbaik dan strategi campuran titik pelana</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan jumlah loket sebagaimana dirumuskan pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (menyimpulkan jumlah loket) diurai lebih dulu, sebab kekeliruan pada antrean dan jadwal shift umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan jumlah loket diringkas oleh pakem cabang berikut: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan jumlah loket pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan jumlah loket dari awal sampai akhir: rumusan soal, penerapan pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop pada menyimpulkan jumlah loket, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan jumlah loket yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan jumlah loket dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini antrean dan jadwal shift dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa jumlah pelayan") dan subbab berikutnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa jumlah pelayan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan jumlah loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat biaya antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan jumlah loket sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat biaya antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat biaya antrean secara tepat dalam rangkaian antrean dan jadwal shift. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat biaya antrean dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat biaya antrean dalam antrean dan jadwal shift</li>
    <li>Kerangka: Nash tanggapan terbaik dan strategi campuran titik pelana; kerangka kerja terkait: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat biaya antrean, dibaca persis dalam pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Istilah penyusunnya — mencatat biaya antrean — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam antrean dan jadwal shift. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Nash tanggapan terbaik dan strategi campuran titik pelana. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat biaya antrean.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat biaya antrean, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang antrean dan jadwal shift yang memuat mencatat biaya antrean: diketahui dan ditanyakan ditulis lebih dulu, pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus diterapkan pada mencatat biaya antrean baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat biaya antrean diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat biaya antrean, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini antrean dan jadwal shift dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan jumlah loket") dan subbab berikutnya ("Latihan menghitung ukuran antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan jumlah loket" sebagai bekal masuk; tanpa bekal itu, mencatat biaya antrean kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung ukuran antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung ukuran antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung ukuran antrean secara tepat dalam rangkaian antrean dan jadwal shift. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menghitung ukuran antrean dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung ukuran antrean dalam antrean dan jadwal shift</li>
    <li>Kerangka: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi; dimensi hitung terkait: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menghitung ukuran antrean sebagaimana dirumuskan pakem cabang Matematika Terapan: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (latihan menghitung ukuran antrean) diurai lebih dulu, sebab kekeliruan pada antrean dan jadwal shift umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menghitung ukuran antrean diringkas oleh pakem cabang berikut: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menghitung ukuran antrean pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menghitung ukuran antrean dari awal sampai akhir: rumusan soal, penerapan pakem dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n pada latihan menghitung ukuran antrean, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menghitung ukuran antrean yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menghitung ukuran antrean dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam antrean dan jadwal shift. Ruang subbab sebelumnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat biaya antrean" sebagai bekal masuk; tanpa bekal itu, latihan menghitung ukuran antrean kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal antrean dan jadwal shift untuk dipakai pada bab berikutnya, "Kajian kasus loket bandara". Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menghitung ukuran antrean sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menghitung ukuran antrean rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam antrean dan jadwal shift. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem program linier titik pojok, infeasible-unbounded, simpleks slack-surplus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus loket bandara</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model M/M/c dan Analisis Biaya" (Bidang Matematika, cabang Matematika Terapan, kelompok 05. Model Antrean, Simulasi, dan Inventori). Isi bab bergerak melalui membaca data; Menghitung; Memutuskan; Menyimpulkan jumlah loket. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kajian kasus loket bandara sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca data secara tepat dalam rangkaian kajian kasus loket bandara. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok membaca data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data dalam kajian kasus loket bandara</li>
    <li>Kerangka: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu; dimensi hitung terkait: siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: membaca data dipahami mengikuti pakem cabang Matematika Terapan — EOQ akar(2DS/H), ROP = d.L + stok pengaman, dan pohon keputusan EMV. Unsur istilah yang menyusunnya (membaca data) diurai lebih dulu, sebab kekeliruan pada kajian kasus loket bandara umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada membaca data bertumpu pada pakem cabang ini: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal membaca data dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus loket bandara diambil kasus yang memuat membaca data, lalu membaca data dikerjakan mengikuti pakem kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data membaca data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga membaca data harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus loket bandara. Ruang subbab berikutnya ("Menghitung") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca data meletakkan bekal bagi seluruh rangkaian kajian kasus loket bandara. Ke depan, hasilnya diteruskan ke "Menghitung", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan kajian kasus loket bandara dengan pakem siklus pemodelan Blum tujuh tahap: konstruksi hingga validasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada membaca data, kekeliruan khas pembaca adalah tertukar antara membaca data dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung secara tepat dalam rangkaian kajian kasus loket bandara. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menghitung dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghitung dalam kajian kasus loket bandara</li>
    <li>Kerangka: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; kerangka kerja terkait: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menghitung, dibaca persis dalam pakem cabang Matematika Terapan: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Istilah penyusunnya — menghitung — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus loket bandara. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menghitung.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menghitung, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus loket bandara yang memuat menghitung: diketahui dan ditanyakan ditulis lebih dulu, pakem Nash tanggapan terbaik dan strategi campuran titik pelana diterapkan pada menghitung baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menghitung diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menghitung, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus loket bandara. Ruang subbab sebelumnya ("Membaca data") dan subbab berikutnya ("Memutuskan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca data" sebagai bekal masuk; tanpa bekal itu, menghitung kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memutuskan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Terapan, pokok ini bertumpu pada pakem dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menghitung ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Memutuskan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memutuskan secara tepat dalam rangkaian kajian kasus loket bandara. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memutuskan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memutuskan dalam kajian kasus loket bandara</li>
    <li>Kerangka: Malthus lawan logistik daya dukung K dan Lotka-Volterra predator-mangsa; dimensi hitung terkait: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memutuskan dipahami mengikuti pakem cabang Matematika Terapan — dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n. Pembaca dikenalkan pada kosakata pokoknya — memutuskan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus loket bandara, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memutuskan bertumpu pada pakem cabang ini: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memutuskan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus loket bandara diambil kasus yang memuat memutuskan, lalu memutuskan dikerjakan mengikuti pakem Nash tanggapan terbaik dan strategi campuran titik pelana sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memutuskan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memutuskan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus loket bandara. Ruang subbab sebelumnya ("Menghitung") dan subbab berikutnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menghitung" sebagai bekal masuk; tanpa bekal itu, memutuskan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan jumlah loket", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan kajian kasus loket bandara dengan pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan jumlah loket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan jumlah loket secara tepat dalam rangkaian kajian kasus loket bandara. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan jumlah loket dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan jumlah loket dalam kajian kasus loket bandara</li>
    <li>Kerangka: reliabilitas RBD seri AND paralel redundansi dan Weibull beta; kerangka kerja terkait: kesamaan geometrik faktor skala dan Buckingham-Pi Re = rho V L/mu</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan jumlah loket sebagaimana dirumuskan pakem cabang Matematika Terapan: reliabilitas RBD seri AND paralel redundansi dan Weibull beta. Unsur istilah yang menyusunnya (menyimpulkan jumlah loket) diurai lebih dulu, sebab kekeliruan pada kajian kasus loket bandara umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan jumlah loket diringkas oleh pakem cabang berikut: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan jumlah loket pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan jumlah loket dari awal sampai akhir: rumusan soal, penerapan pakem dualitas kuat dan complementary slackness, Hungarian Diversifikasi n x n pada menyimpulkan jumlah loket, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan jumlah loket yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan jumlah loket dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus loket bandara. Ruang subbab sebelumnya ("Memutuskan") dan subbab berikutnya ("Mencatat biaya antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memutuskan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan jumlah loket kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat biaya antrean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Terapan ditopang oleh pakem CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan jumlah loket sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat biaya antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat biaya antrean secara tepat dalam rangkaian kajian kasus loket bandara. Pada akhir subbab, pembaca sanggup membedakan mencatat biaya antrean dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kajian kasus loket bandara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat biaya antrean dalam kajian kasus loket bandara</li>
    <li>Kerangka: program linier titik pojok, infeasible-unbounded, simpleks slack-surplus; dimensi hitung terkait: kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat biaya antrean dipahami mengikuti pakem cabang Matematika Terapan — antrean M/M/1 L = rho/(1-rho) hukum Little L = lambda W. Unsur istilah yang menyusunnya (mencatat biaya antrean) diurai lebih dulu, sebab kekeliruan pada kajian kasus loket bandara umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat biaya antrean bertumpu pada pakem cabang ini: CPM deterministik lawan PERT (a+4m+b)/6 dan Johnson untuk flow-shop. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat biaya antrean dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus loket bandara diambil kasus yang memuat mencatat biaya antrean, lalu mencatat biaya antrean dikerjakan mengikuti pakem reliabilitas RBD seri AND paralel redundansi dan Weibull beta sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat biaya antrean dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat biaya antrean harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus loket bandara. Ruang subbab sebelumnya ("Menyimpulkan jumlah loket") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan jumlah loket" sebagai bekal masuk; tanpa bekal itu, mencatat biaya antrean kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok 05. Model Antrean, Simulasi, dan Inventori. Dalam susunan cabang Matematika Terapan, subbab ini menempati simpul yang menghubungkan kajian kasus loket bandara dengan pakem kalibrasi-verifikasi: NSE dan R-squared, kuadrat terkecil minim residu; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat biaya antrean, kekeliruan khas pembaca adalah tertukar antara mencatat biaya antrean dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>
