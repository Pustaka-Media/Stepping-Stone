<h1>Geometri Komputasi</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Buku "Geometri Komputasi" menguraikan rangkaian bab berikut: titik dan vektor dalam program; operasi vektor untuk geometri; hasil kali silang dan orientasi; luas poligon lewat rumus shoelace; uji titik di dalam poligon; convex hull secara sederhana; algoritma sapuan garis; jarak titik ke segmen garis — seluruhnya dibatasi pada judul bab tersebut. Buku-buku lain dalam kelompok 06. Geometri Modern yang sama — Buku 22 ("Geometri Non-Euclid Pengenalan"); Buku 23 ("Geometri Projektif") — membahas pokoknya masing-masing dan tidak diulang di sini. Sisanya sengaja tidak dimasukkan ke dalam buku ini.</p>

<details>
<summary><h2>Bab 1: Titik dan vektor dalam program</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui menyimpan titik sebagai pasangan; Vektor sebagai selisih titik; Operasi dasar; Contoh program kecil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan titik dan vektor dalam program sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Menyimpan titik sebagai pasangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpan titik sebagai pasangan secara tepat dalam rangkaian titik dan vektor dalam program. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpan titik sebagai pasangan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpan titik sebagai pasangan dalam titik dan vektor dalam program</li>
    <li>Kerangka: syarat berpenyiku 90 derajat dan berpelurus 180 derajat; dimensi hitung terkait: tripel Pythagoras pada segitiga siku-siku</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpan titik sebagai pasangan, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Pembaca dikenalkan pada kosakata pokoknya — menyimpan titik sebagai pasangan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di titik dan vektor dalam program, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: fraktal Sierpinski dan Koch serta isometri determinan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpan titik sebagai pasangan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpan titik sebagai pasangan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang titik dan vektor dalam program yang memuat menyimpan titik sebagai pasangan: diketahui dan ditanyakan ditulis lebih dulu, pakem konstruksi berjangka-penggaris serta GPS trilaterasi diterapkan pada menyimpan titik sebagai pasangan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpan titik sebagai pasangan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpan titik sebagai pasangan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini titik dan vektor dalam program dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Vektor sebagai selisih titik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, menyimpan titik sebagai pasangan meletakkan bekal bagi seluruh rangkaian titik dan vektor dalam program. Ke depan, hasilnya diteruskan ke "Vektor sebagai selisih titik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Vektor sebagai selisih titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan vektor sebagai selisih titik secara tepat dalam rangkaian titik dan vektor dalam program. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai vektor sebagai selisih titik — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok vektor sebagai selisih titik dalam titik dan vektor dalam program</li>
    <li>Kerangka: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; kerangka kerja terkait: tripel Pythagoras pada segitiga siku-siku</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti vektor sebagai selisih titik sebagaimana dirumuskan pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Unsur istilah yang menyusunnya (vektor sebagai selisih titik) diurai lebih dulu, sebab kekeliruan pada titik dan vektor dalam program umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur vektor sebagai selisih titik diringkas oleh pakem cabang berikut: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi vektor sebagai selisih titik pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus vektor sebagai selisih titik dari awal sampai akhir: rumusan soal, penerapan pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang pada vektor sebagai selisih titik, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data vektor sebagai selisih titik yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang vektor sebagai selisih titik dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam titik dan vektor dalam program. Ruang subbab sebelumnya ("Menyimpan titik sebagai pasangan") dan subbab berikutnya ("Operasi dasar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpan titik sebagai pasangan" sebagai bekal masuk; tanpa bekal itu, vektor sebagai selisih titik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Operasi dasar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem konstruksi berjangka-penggaris serta GPS trilaterasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil vektor sebagai selisih titik sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada vektor sebagai selisih titik rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam titik dan vektor dalam program. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Operasi dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan operasi dasar secara tepat dalam rangkaian titik dan vektor dalam program. Pada akhir subbab, pembaca sanggup membedakan operasi dasar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam titik dan vektor dalam program.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok operasi dasar dalam titik dan vektor dalam program</li>
    <li>Kerangka: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur; dimensi hitung terkait: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: operasi dasar dipahami mengikuti pakem cabang Geometri — lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Unsur istilah yang menyusunnya (operasi dasar) diurai lebih dulu, sebab kekeliruan pada titik dan vektor dalam program umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada operasi dasar bertumpu pada pakem cabang ini: fraktal Sierpinski dan Koch serta isometri determinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal operasi dasar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi titik dan vektor dalam program diambil kasus yang memuat operasi dasar, lalu operasi dasar dikerjakan mengikuti pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data operasi dasar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga operasi dasar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam titik dan vektor dalam program. Ruang subbab sebelumnya ("Vektor sebagai selisih titik") dan subbab berikutnya ("Contoh program kecil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Vektor sebagai selisih titik" sebagai bekal masuk; tanpa bekal itu, operasi dasar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh program kecil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan titik dan vektor dalam program dengan pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada operasi dasar, kekeliruan khas pembaca adalah tertukar antara operasi dasar dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Contoh program kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program kecil secara tepat dalam rangkaian titik dan vektor dalam program. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh program kecil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh program kecil dalam titik dan vektor dalam program</li>
    <li>Kerangka: tripel Pythagoras pada segitiga siku-siku; kerangka kerja terkait: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh program kecil, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Unsur istilah yang menyusunnya (contoh program kecil) diurai lebih dulu, sebab kekeliruan pada titik dan vektor dalam program umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: geometri bola Riemann dan sajian proyektif dua-titik-hilang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh program kecil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh program kecil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang titik dan vektor dalam program yang memuat contoh program kecil: diketahui dan ditanyakan ditulis lebih dulu, pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur diterapkan pada contoh program kecil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh program kecil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh program kecil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam titik dan vektor dalam program. Ruang subbab sebelumnya ("Operasi dasar") dan subbab berikutnya ("Latihan menuliskan langkah algoritme") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Operasi dasar" sebagai bekal masuk; tanpa bekal itu, contoh program kecil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menuliskan langkah algoritme", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menuliskan langkah algoritme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menuliskan langkah algoritme secara tepat dalam rangkaian titik dan vektor dalam program. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menuliskan langkah algoritme — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menuliskan langkah algoritme dalam titik dan vektor dalam program</li>
    <li>Kerangka: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1; dimensi hitung terkait: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menuliskan langkah algoritme dipahami mengikuti pakem cabang Geometri — lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Pembaca dikenalkan pada kosakata pokoknya — latihan menuliskan langkah algoritme — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di titik dan vektor dalam program, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menuliskan langkah algoritme bertumpu pada pakem cabang ini: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menuliskan langkah algoritme dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi titik dan vektor dalam program diambil kasus yang memuat latihan menuliskan langkah algoritme, lalu latihan menuliskan langkah algoritme dikerjakan mengikuti pakem fraktal Sierpinski dan Koch serta isometri determinan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menuliskan langkah algoritme dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menuliskan langkah algoritme harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam titik dan vektor dalam program. Ruang subbab sebelumnya ("Contoh program kecil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh program kecil" sebagai bekal masuk; tanpa bekal itu, latihan menuliskan langkah algoritme kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal titik dan vektor dalam program untuk dipakai pada bab berikutnya, "Operasi vektor untuk geometri". Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan titik dan vektor dalam program dengan pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menuliskan langkah algoritme, kekeliruan khas pembaca adalah tertukar antara latihan menuliskan langkah algoritme dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Operasi vektor untuk geometri</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui penjumlahan vektor; Perkalian skalar; Panjang vektor; Contoh hitungan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan operasi vektor untuk geometri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penjumlahan vektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penjumlahan vektor secara tepat dalam rangkaian operasi vektor untuk geometri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok penjumlahan vektor tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penjumlahan vektor dalam operasi vektor untuk geometri</li>
    <li>Kerangka: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik; dimensi hitung terkait: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penjumlahan vektor dipahami mengikuti pakem cabang Geometri — geometri bola Riemann dan sajian proyektif dua-titik-hilang. Unsur istilah yang menyusunnya (penjumlahan vektor) diurai lebih dulu, sebab kekeliruan pada operasi vektor untuk geometri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penjumlahan vektor bertumpu pada pakem cabang ini: tripel Pythagoras pada segitiga siku-siku. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penjumlahan vektor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi operasi vektor untuk geometri diambil kasus yang memuat penjumlahan vektor, lalu penjumlahan vektor dikerjakan mengikuti pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penjumlahan vektor dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penjumlahan vektor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam operasi vektor untuk geometri. Ruang subbab berikutnya ("Perkalian skalar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, penjumlahan vektor meletakkan bekal bagi seluruh rangkaian operasi vektor untuk geometri. Ke depan, hasilnya diteruskan ke "Perkalian skalar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan operasi vektor untuk geometri dengan pakem fraktal Sierpinski dan Koch serta isometri determinan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Perkalian skalar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perkalian skalar secara tepat dalam rangkaian operasi vektor untuk geometri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil perkalian skalar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perkalian skalar dalam operasi vektor untuk geometri</li>
    <li>Kerangka: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x); kerangka kerja terkait: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perkalian skalar dipahami mengikuti pakem cabang Geometri — geometri bola Riemann dan sajian proyektif dua-titik-hilang. Unsur istilah yang menyusunnya (perkalian skalar) diurai lebih dulu, sebab kekeliruan pada operasi vektor untuk geometri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perkalian skalar bertumpu pada pakem cabang ini: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perkalian skalar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi operasi vektor untuk geometri diambil kasus yang memuat perkalian skalar, lalu perkalian skalar dikerjakan mengikuti pakem fraktal Sierpinski dan Koch serta isometri determinan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perkalian skalar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perkalian skalar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini operasi vektor untuk geometri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penjumlahan vektor") dan subbab berikutnya ("Panjang vektor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penjumlahan vektor" sebagai bekal masuk; tanpa bekal itu, perkalian skalar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Panjang vektor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan operasi vektor untuk geometri dengan pakem konstruksi berjangka-penggaris serta GPS trilaterasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada perkalian skalar, kekeliruan khas pembaca adalah tertukar antara perkalian skalar dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Panjang vektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan panjang vektor secara tepat dalam rangkaian operasi vektor untuk geometri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil panjang vektor dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok panjang vektor dalam operasi vektor untuk geometri</li>
    <li>Kerangka: konstruksi berjangka-penggaris serta GPS trilaterasi; dimensi hitung terkait: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: panjang vektor dipahami mengikuti pakem cabang Geometri — geometri bola Riemann dan sajian proyektif dua-titik-hilang. Pembaca dikenalkan pada kosakata pokoknya — panjang vektor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di operasi vektor untuk geometri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada panjang vektor bertumpu pada pakem cabang ini: tripel Pythagoras pada segitiga siku-siku. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal panjang vektor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi operasi vektor untuk geometri diambil kasus yang memuat panjang vektor, lalu panjang vektor dikerjakan mengikuti pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data panjang vektor dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga panjang vektor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam operasi vektor untuk geometri. Ruang subbab sebelumnya ("Perkalian skalar") dan subbab berikutnya ("Contoh hitungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perkalian skalar" sebagai bekal masuk; tanpa bekal itu, panjang vektor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh hitungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan operasi vektor untuk geometri dengan pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Contoh hitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh hitungan secara tepat dalam rangkaian operasi vektor untuk geometri. Pada akhir subbab, pembaca sanggup membedakan contoh hitungan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam operasi vektor untuk geometri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh hitungan dalam operasi vektor untuk geometri</li>
    <li>Kerangka: fraktal Sierpinski dan Koch serta isometri determinan; kerangka kerja terkait: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh hitungan, dibaca persis dalam pakem cabang Geometri: geometri bola Riemann dan sajian proyektif dua-titik-hilang. Pembaca dikenalkan pada kosakata pokoknya — contoh hitungan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di operasi vektor untuk geometri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: tripel Pythagoras pada segitiga siku-siku. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh hitungan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh hitungan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang operasi vektor untuk geometri yang memuat contoh hitungan: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat diterapkan pada contoh hitungan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh hitungan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh hitungan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam operasi vektor untuk geometri. Ruang subbab sebelumnya ("Panjang vektor") dan subbab berikutnya ("Memeriksa hasil dengan gambar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Panjang vektor" sebagai bekal masuk; tanpa bekal itu, contoh hitungan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil dengan gambar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh hitungan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tripel Pythagoras pada segitiga siku-siku); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa hasil dengan gambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil dengan gambar secara tepat dalam rangkaian operasi vektor untuk geometri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil dengan gambar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dengan gambar dalam operasi vektor untuk geometri</li>
    <li>Kerangka: geometri bola Riemann dan sajian proyektif dua-titik-hilang; dimensi hitung terkait: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil dengan gambar sebagaimana dirumuskan pakem cabang Geometri: geometri bola Riemann dan sajian proyektif dua-titik-hilang. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil dengan gambar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di operasi vektor untuk geometri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil dengan gambar diringkas oleh pakem cabang berikut: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil dengan gambar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dengan gambar dari awal sampai akhir: rumusan soal, penerapan pakem tripel Pythagoras pada segitiga siku-siku pada memeriksa hasil dengan gambar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil dengan gambar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dengan gambar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini operasi vektor untuk geometri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh hitungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh hitungan" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil dengan gambar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal operasi vektor untuk geometri untuk dipakai pada bab berikutnya, "Hasil kali silang dan orientasi". Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil dengan gambar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa hasil dengan gambar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam operasi vektor untuk geometri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Hasil kali silang dan orientasi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui nilai silang dua dimensi; Tanda menentukan arah; Contoh tiga titik; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan hasil kali silang dan orientasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Nilai silang dua dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nilai silang dua dimensi secara tepat dalam rangkaian hasil kali silang dan orientasi. Pada akhir subbab, pembaca sanggup membedakan nilai silang dua dimensi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam hasil kali silang dan orientasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok nilai silang dua dimensi dalam hasil kali silang dan orientasi</li>
    <li>Kerangka: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang; dimensi hitung terkait: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah nilai silang dua dimensi, dibaca persis dalam pakem cabang Geometri: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Istilah penyusunnya — nilai silang dua dimensi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hasil kali silang dan orientasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: geometri bola Riemann dan sajian proyektif dua-titik-hilang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks nilai silang dua dimensi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada nilai silang dua dimensi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hasil kali silang dan orientasi yang memuat nilai silang dua dimensi: diketahui dan ditanyakan ditulis lebih dulu, pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k diterapkan pada nilai silang dua dimensi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada nilai silang dua dimensi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada nilai silang dua dimensi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam hasil kali silang dan orientasi. Ruang subbab berikutnya ("Tanda menentukan arah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, nilai silang dua dimensi meletakkan bekal bagi seluruh rangkaian hasil kali silang dan orientasi. Ke depan, hasilnya diteruskan ke "Tanda menentukan arah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem tripel Pythagoras pada segitiga siku-siku dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Tanda menentukan arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tanda menentukan arah secara tepat dalam rangkaian hasil kali silang dan orientasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tanda menentukan arah tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok tanda menentukan arah dalam hasil kali silang dan orientasi</li>
    <li>Kerangka: syarat berpenyiku 90 derajat dan berpelurus 180 derajat; kerangka kerja terkait: konstruksi berjangka-penggaris serta GPS trilaterasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tanda menentukan arah dipahami mengikuti pakem cabang Geometri — tripel Pythagoras pada segitiga siku-siku. Pembaca dikenalkan pada kosakata pokoknya — tanda menentukan arah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hasil kali silang dan orientasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tanda menentukan arah bertumpu pada pakem cabang ini: fraktal Sierpinski dan Koch serta isometri determinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tanda menentukan arah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hasil kali silang dan orientasi diambil kasus yang memuat tanda menentukan arah, lalu tanda menentukan arah dikerjakan mengikuti pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tanda menentukan arah dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tanda menentukan arah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam hasil kali silang dan orientasi. Ruang subbab sebelumnya ("Nilai silang dua dimensi") dan subbab berikutnya ("Contoh tiga titik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Nilai silang dua dimensi" sebagai bekal masuk; tanpa bekal itu, tanda menentukan arah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh tiga titik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan hasil kali silang dan orientasi dengan pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tanda menentukan arah, kekeliruan khas pembaca adalah tertukar antara tanda menentukan arah dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Contoh tiga titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh tiga titik secara tepat dalam rangkaian hasil kali silang dan orientasi. Pada akhir subbab, pembaca sanggup membedakan contoh tiga titik dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam hasil kali silang dan orientasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh tiga titik dalam hasil kali silang dan orientasi</li>
    <li>Kerangka: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; dimensi hitung terkait: konstruksi berjangka-penggaris serta GPS trilaterasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh tiga titik sebagaimana dirumuskan pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Pembaca dikenalkan pada kosakata pokoknya — contoh tiga titik — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hasil kali silang dan orientasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh tiga titik diringkas oleh pakem cabang berikut: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh tiga titik pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh tiga titik dari awal sampai akhir: rumusan soal, penerapan pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang pada contoh tiga titik, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh tiga titik yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh tiga titik dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini hasil kali silang dan orientasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Tanda menentukan arah") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Tanda menentukan arah" sebagai bekal masuk; tanpa bekal itu, contoh tiga titik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh tiga titik sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh tiga titik rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam hasil kali silang dan orientasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian hasil kali silang dan orientasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam hasil kali silang dan orientasi</li>
    <li>Kerangka: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur; kerangka kerja terkait: konstruksi berjangka-penggaris serta GPS trilaterasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Geometri — postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada hasil kali silang dan orientasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hasil kali silang dan orientasi diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hasil kali silang dan orientasi. Ruang subbab sebelumnya ("Contoh tiga titik") dan subbab berikutnya ("Menaksir waktu proses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh tiga titik" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menaksir waktu proses", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan hasil kali silang dan orientasi dengan pakem lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa hasil, kekeliruan khas pembaca adalah tertukar antara memeriksa hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir waktu proses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menaksir waktu proses secara tepat dalam rangkaian hasil kali silang dan orientasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menaksir waktu proses — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menaksir waktu proses dalam hasil kali silang dan orientasi</li>
    <li>Kerangka: tripel Pythagoras pada segitiga siku-siku; dimensi hitung terkait: fraktal Sierpinski dan Koch serta isometri determinan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menaksir waktu proses, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Pembaca dikenalkan pada kosakata pokoknya — menaksir waktu proses — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hasil kali silang dan orientasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menaksir waktu proses.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menaksir waktu proses, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hasil kali silang dan orientasi yang memuat menaksir waktu proses: diketahui dan ditanyakan ditulis lebih dulu, pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang diterapkan pada menaksir waktu proses baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menaksir waktu proses diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menaksir waktu proses, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini hasil kali silang dan orientasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menaksir waktu proses kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal hasil kali silang dan orientasi untuk dipakai pada bab berikutnya, "Luas poligon lewat rumus shoelace". Pada peta cabang Geometri, pokok ini bertumpu pada pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menaksir waktu proses ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Luas poligon lewat rumus shoelace</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui menjumlah silang koordinat; Membagi dua hasil; Contoh segitiga; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan luas poligon lewat rumus shoelace sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Menjumlah silang koordinat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjumlah silang koordinat secara tepat dalam rangkaian luas poligon lewat rumus shoelace. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menjumlah silang koordinat dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menjumlah silang koordinat dalam luas poligon lewat rumus shoelace</li>
    <li>Kerangka: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1; dimensi hitung terkait: fraktal Sierpinski dan Koch serta isometri determinan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menjumlah silang koordinat dipahami mengikuti pakem cabang Geometri — unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Istilah penyusunnya — menjumlah silang koordinat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam luas poligon lewat rumus shoelace. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menjumlah silang koordinat bertumpu pada pakem cabang ini: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menjumlah silang koordinat dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi luas poligon lewat rumus shoelace diambil kasus yang memuat menjumlah silang koordinat, lalu menjumlah silang koordinat dikerjakan mengikuti pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menjumlah silang koordinat dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menjumlah silang koordinat harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam luas poligon lewat rumus shoelace. Ruang subbab berikutnya ("Membagi dua hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, menjumlah silang koordinat meletakkan bekal bagi seluruh rangkaian luas poligon lewat rumus shoelace. Ke depan, hasilnya diteruskan ke "Membagi dua hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan luas poligon lewat rumus shoelace dengan pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menjumlah silang koordinat, kekeliruan khas pembaca adalah tertukar antara menjumlah silang koordinat dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Membagi dua hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membagi dua hasil secara tepat dalam rangkaian luas poligon lewat rumus shoelace. Pada akhir subbab, pembaca sanggup membedakan membagi dua hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam luas poligon lewat rumus shoelace.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membagi dua hasil dalam luas poligon lewat rumus shoelace</li>
    <li>Kerangka: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik; kerangka kerja terkait: fraktal Sierpinski dan Koch serta isometri determinan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membagi dua hasil sebagaimana dirumuskan pakem cabang Geometri: tripel Pythagoras pada segitiga siku-siku. Pembaca dikenalkan pada kosakata pokoknya — membagi dua hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di luas poligon lewat rumus shoelace, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membagi dua hasil diringkas oleh pakem cabang berikut: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi membagi dua hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus membagi dua hasil dari awal sampai akhir: rumusan soal, penerapan pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang pada membagi dua hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data membagi dua hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang membagi dua hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam luas poligon lewat rumus shoelace. Ruang subbab sebelumnya ("Menjumlah silang koordinat") dan subbab berikutnya ("Contoh segitiga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menjumlah silang koordinat" sebagai bekal masuk; tanpa bekal itu, membagi dua hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh segitiga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membagi dua hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada membagi dua hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam luas poligon lewat rumus shoelace. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Contoh segitiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh segitiga secara tepat dalam rangkaian luas poligon lewat rumus shoelace. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh segitiga — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh segitiga dalam luas poligon lewat rumus shoelace</li>
    <li>Kerangka: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x); dimensi hitung terkait: geometri bola Riemann dan sajian proyektif dua-titik-hilang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh segitiga sebagaimana dirumuskan pakem cabang Geometri: tripel Pythagoras pada segitiga siku-siku. Unsur istilah yang menyusunnya (contoh segitiga) diurai lebih dulu, sebab kekeliruan pada luas poligon lewat rumus shoelace umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh segitiga diringkas oleh pakem cabang berikut: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh segitiga pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh segitiga dari awal sampai akhir: rumusan soal, penerapan pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k pada contoh segitiga, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh segitiga yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh segitiga dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam luas poligon lewat rumus shoelace. Ruang subbab sebelumnya ("Membagi dua hasil") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membagi dua hasil" sebagai bekal masuk; tanpa bekal itu, contoh segitiga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem konstruksi berjangka-penggaris serta GPS trilaterasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh segitiga sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh segitiga rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam luas poligon lewat rumus shoelace. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian luas poligon lewat rumus shoelace. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam luas poligon lewat rumus shoelace</li>
    <li>Kerangka: konstruksi berjangka-penggaris serta GPS trilaterasi; kerangka kerja terkait: geometri bola Riemann dan sajian proyektif dua-titik-hilang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Geometri: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada luas poligon lewat rumus shoelace umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang luas poligon lewat rumus shoelace yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem konstruksi berjangka-penggaris serta GPS trilaterasi diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini luas poligon lewat rumus shoelace dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh segitiga") dan subbab berikutnya ("Latihan menuliskan langkah algoritme") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh segitiga" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menuliskan langkah algoritme", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menuliskan langkah algoritme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menuliskan langkah algoritme secara tepat dalam rangkaian luas poligon lewat rumus shoelace. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menuliskan langkah algoritme — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menuliskan langkah algoritme dalam luas poligon lewat rumus shoelace</li>
    <li>Kerangka: fraktal Sierpinski dan Koch serta isometri determinan; dimensi hitung terkait: geometri bola Riemann dan sajian proyektif dua-titik-hilang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menuliskan langkah algoritme sebagaimana dirumuskan pakem cabang Geometri: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Pembaca dikenalkan pada kosakata pokoknya — latihan menuliskan langkah algoritme — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di luas poligon lewat rumus shoelace, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menuliskan langkah algoritme diringkas oleh pakem cabang berikut: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menuliskan langkah algoritme pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menuliskan langkah algoritme dari awal sampai akhir: rumusan soal, penerapan pakem translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x) pada latihan menuliskan langkah algoritme, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menuliskan langkah algoritme yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menuliskan langkah algoritme dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam luas poligon lewat rumus shoelace. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, latihan menuliskan langkah algoritme kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal luas poligon lewat rumus shoelace untuk dipakai pada bab berikutnya, "Uji titik di dalam poligon". Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menuliskan langkah algoritme sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menuliskan langkah algoritme rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam luas poligon lewat rumus shoelace. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Uji titik di dalam poligon</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui aturan sinar mendatar; Menghitung perpotongan; Contoh titik di dalam; Memeriksa kasus tepi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan uji titik di dalam poligon sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Aturan sinar mendatar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aturan sinar mendatar secara tepat dalam rangkaian uji titik di dalam poligon. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aturan sinar mendatar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok aturan sinar mendatar dalam uji titik di dalam poligon</li>
    <li>Kerangka: geometri bola Riemann dan sajian proyektif dua-titik-hilang; dimensi hitung terkait: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aturan sinar mendatar, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Unsur istilah yang menyusunnya (aturan sinar mendatar) diurai lebih dulu, sebab kekeliruan pada uji titik di dalam poligon umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: tripel Pythagoras pada segitiga siku-siku. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aturan sinar mendatar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aturan sinar mendatar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang uji titik di dalam poligon yang memuat aturan sinar mendatar: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat diterapkan pada aturan sinar mendatar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aturan sinar mendatar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aturan sinar mendatar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini uji titik di dalam poligon dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Menghitung perpotongan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aturan sinar mendatar meletakkan bekal bagi seluruh rangkaian uji titik di dalam poligon. Ke depan, hasilnya diteruskan ke "Menghitung perpotongan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung perpotongan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung perpotongan secara tepat dalam rangkaian uji titik di dalam poligon. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menghitung perpotongan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghitung perpotongan dalam uji titik di dalam poligon</li>
    <li>Kerangka: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang; kerangka kerja terkait: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menghitung perpotongan sebagaimana dirumuskan pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Istilah penyusunnya — menghitung perpotongan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam uji titik di dalam poligon. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menghitung perpotongan diringkas oleh pakem cabang berikut: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menghitung perpotongan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menghitung perpotongan dari awal sampai akhir: rumusan soal, penerapan pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang pada menghitung perpotongan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menghitung perpotongan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menghitung perpotongan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam uji titik di dalam poligon. Ruang subbab sebelumnya ("Aturan sinar mendatar") dan subbab berikutnya ("Contoh titik di dalam") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Aturan sinar mendatar" sebagai bekal masuk; tanpa bekal itu, menghitung perpotongan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh titik di dalam", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem tripel Pythagoras pada segitiga siku-siku; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menghitung perpotongan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menghitung perpotongan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam uji titik di dalam poligon. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Contoh titik di dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh titik di dalam secara tepat dalam rangkaian uji titik di dalam poligon. Pada akhir subbab, pembaca sanggup membedakan contoh titik di dalam dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam uji titik di dalam poligon.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh titik di dalam dalam uji titik di dalam poligon</li>
    <li>Kerangka: syarat berpenyiku 90 derajat dan berpelurus 180 derajat; dimensi hitung terkait: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh titik di dalam dipahami mengikuti pakem cabang Geometri — lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Unsur istilah yang menyusunnya (contoh titik di dalam) diurai lebih dulu, sebab kekeliruan pada uji titik di dalam poligon umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh titik di dalam bertumpu pada pakem cabang ini: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh titik di dalam dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi uji titik di dalam poligon diambil kasus yang memuat contoh titik di dalam, lalu contoh titik di dalam dikerjakan mengikuti pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh titik di dalam dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh titik di dalam harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam uji titik di dalam poligon. Ruang subbab sebelumnya ("Menghitung perpotongan") dan subbab berikutnya ("Memeriksa kasus tepi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menghitung perpotongan" sebagai bekal masuk; tanpa bekal itu, contoh titik di dalam kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kasus tepi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan uji titik di dalam poligon dengan pakem fraktal Sierpinski dan Koch serta isometri determinan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh titik di dalam, kekeliruan khas pembaca adalah tertukar antara contoh titik di dalam dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa kasus tepi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kasus tepi secara tepat dalam rangkaian uji titik di dalam poligon. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kasus tepi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kasus tepi dalam uji titik di dalam poligon</li>
    <li>Kerangka: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; kerangka kerja terkait: syarat berpenyiku 90 derajat dan berpelurus 180 derajat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kasus tepi dipahami mengikuti pakem cabang Geometri — lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kasus tepi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di uji titik di dalam poligon, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kasus tepi bertumpu pada pakem cabang ini: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kasus tepi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi uji titik di dalam poligon diambil kasus yang memuat memeriksa kasus tepi, lalu memeriksa kasus tepi dikerjakan mengikuti pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kasus tepi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kasus tepi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini uji titik di dalam poligon dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh titik di dalam") dan subbab berikutnya ("Memeriksa hasil dengan gambar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh titik di dalam" sebagai bekal masuk; tanpa bekal itu, memeriksa kasus tepi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil dengan gambar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan uji titik di dalam poligon dengan pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa kasus tepi, kekeliruan khas pembaca adalah tertukar antara memeriksa kasus tepi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa hasil dengan gambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil dengan gambar secara tepat dalam rangkaian uji titik di dalam poligon. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dengan gambar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam uji titik di dalam poligon.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dengan gambar dalam uji titik di dalam poligon</li>
    <li>Kerangka: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur; dimensi hitung terkait: syarat berpenyiku 90 derajat dan berpelurus 180 derajat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil dengan gambar, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Istilah penyusunnya — memeriksa hasil dengan gambar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam uji titik di dalam poligon. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: konstruksi berjangka-penggaris serta GPS trilaterasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil dengan gambar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil dengan gambar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang uji titik di dalam poligon yang memuat memeriksa hasil dengan gambar: diketahui dan ditanyakan ditulis lebih dulu, pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k diterapkan pada memeriksa hasil dengan gambar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil dengan gambar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil dengan gambar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam uji titik di dalam poligon. Ruang subbab sebelumnya ("Memeriksa kasus tepi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa kasus tepi" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil dengan gambar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal uji titik di dalam poligon untuk dipakai pada bab berikutnya, "Convex hull secara sederhana". Pada peta cabang Geometri, pokok ini bertumpu pada pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Convex hull secara sederhana</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui selubung terluar titik; Memilih titik pembentuk; Contoh lima titik; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan convex hull secara sederhana sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Selubung terluar titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan selubung terluar titik secara tepat dalam rangkaian convex hull secara sederhana. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil selubung terluar titik dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok selubung terluar titik dalam convex hull secara sederhana</li>
    <li>Kerangka: tripel Pythagoras pada segitiga siku-siku; dimensi hitung terkait: syarat berpenyiku 90 derajat dan berpelurus 180 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti selubung terluar titik sebagaimana dirumuskan pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Unsur istilah yang menyusunnya (selubung terluar titik) diurai lebih dulu, sebab kekeliruan pada convex hull secara sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur selubung terluar titik diringkas oleh pakem cabang berikut: fraktal Sierpinski dan Koch serta isometri determinan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi selubung terluar titik pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus selubung terluar titik dari awal sampai akhir: rumusan soal, penerapan pakem konstruksi berjangka-penggaris serta GPS trilaterasi pada selubung terluar titik, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data selubung terluar titik yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang selubung terluar titik dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam convex hull secara sederhana. Ruang subbab berikutnya ("Memilih titik pembentuk") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, selubung terluar titik meletakkan bekal bagi seluruh rangkaian convex hull secara sederhana. Ke depan, hasilnya diteruskan ke "Memilih titik pembentuk", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem tripel Pythagoras pada segitiga siku-siku; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil selubung terluar titik sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memilih titik pembentuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memilih titik pembentuk secara tepat dalam rangkaian convex hull secara sederhana. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memilih titik pembentuk — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memilih titik pembentuk dalam convex hull secara sederhana</li>
    <li>Kerangka: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1; kerangka kerja terkait: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memilih titik pembentuk dipahami mengikuti pakem cabang Geometri — lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Unsur istilah yang menyusunnya (memilih titik pembentuk) diurai lebih dulu, sebab kekeliruan pada convex hull secara sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memilih titik pembentuk bertumpu pada pakem cabang ini: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memilih titik pembentuk dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi convex hull secara sederhana diambil kasus yang memuat memilih titik pembentuk, lalu memilih titik pembentuk dikerjakan mengikuti pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memilih titik pembentuk dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memilih titik pembentuk harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam convex hull secara sederhana. Ruang subbab sebelumnya ("Selubung terluar titik") dan subbab berikutnya ("Contoh lima titik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Selubung terluar titik" sebagai bekal masuk; tanpa bekal itu, memilih titik pembentuk kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh lima titik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan convex hull secara sederhana dengan pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memilih titik pembentuk, kekeliruan khas pembaca adalah tertukar antara memilih titik pembentuk dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Contoh lima titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh lima titik secara tepat dalam rangkaian convex hull secara sederhana. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh lima titik — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh lima titik dalam convex hull secara sederhana</li>
    <li>Kerangka: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik; dimensi hitung terkait: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh lima titik, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Pembaca dikenalkan pada kosakata pokoknya — contoh lima titik — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di convex hull secara sederhana, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh lima titik.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh lima titik, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang convex hull secara sederhana yang memuat contoh lima titik: diketahui dan ditanyakan ditulis lebih dulu, pakem tripel Pythagoras pada segitiga siku-siku diterapkan pada contoh lima titik baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh lima titik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh lima titik, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam convex hull secara sederhana. Ruang subbab sebelumnya ("Memilih titik pembentuk") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memilih titik pembentuk" sebagai bekal masuk; tanpa bekal itu, contoh lima titik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh lima titik ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian convex hull secara sederhana. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam convex hull secara sederhana</li>
    <li>Kerangka: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x); kerangka kerja terkait: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Geometri: geometri bola Riemann dan sajian proyektif dua-titik-hilang. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada convex hull secara sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: fraktal Sierpinski dan Koch serta isometri determinan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam convex hull secara sederhana. Ruang subbab sebelumnya ("Contoh lima titik") dan subbab berikutnya ("Menaksir waktu proses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh lima titik" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menaksir waktu proses", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem konstruksi berjangka-penggaris serta GPS trilaterasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir waktu proses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menaksir waktu proses secara tepat dalam rangkaian convex hull secara sederhana. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menaksir waktu proses — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menaksir waktu proses dalam convex hull secara sederhana</li>
    <li>Kerangka: konstruksi berjangka-penggaris serta GPS trilaterasi; dimensi hitung terkait: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menaksir waktu proses dipahami mengikuti pakem cabang Geometri — unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Istilah penyusunnya — menaksir waktu proses — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam convex hull secara sederhana. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menaksir waktu proses bertumpu pada pakem cabang ini: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menaksir waktu proses dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi convex hull secara sederhana diambil kasus yang memuat menaksir waktu proses, lalu menaksir waktu proses dikerjakan mengikuti pakem konstruksi berjangka-penggaris serta GPS trilaterasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menaksir waktu proses dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menaksir waktu proses harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini convex hull secara sederhana dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menaksir waktu proses kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal convex hull secara sederhana untuk dipakai pada bab berikutnya, "Algoritma sapuan garis". Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan convex hull secara sederhana dengan pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menaksir waktu proses, kekeliruan khas pembaca adalah tertukar antara menaksir waktu proses dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Algoritma sapuan garis</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui mengurutkan kejadian; Menyapu dari kiri ke kanan; Contoh kejadian sederhana; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan algoritma sapuan garis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mengurutkan kejadian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengurutkan kejadian secara tepat dalam rangkaian algoritma sapuan garis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mengurutkan kejadian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mengurutkan kejadian dalam algoritma sapuan garis</li>
    <li>Kerangka: fraktal Sierpinski dan Koch serta isometri determinan; dimensi hitung terkait: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mengurutkan kejadian sebagaimana dirumuskan pakem cabang Geometri: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Istilah penyusunnya — mengurutkan kejadian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam algoritma sapuan garis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mengurutkan kejadian diringkas oleh pakem cabang berikut: tripel Pythagoras pada segitiga siku-siku. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mengurutkan kejadian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mengurutkan kejadian dari awal sampai akhir: rumusan soal, penerapan pakem translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x) pada mengurutkan kejadian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mengurutkan kejadian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mengurutkan kejadian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam algoritma sapuan garis. Ruang subbab berikutnya ("Menyapu dari kiri ke kanan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, mengurutkan kejadian meletakkan bekal bagi seluruh rangkaian algoritma sapuan garis. Ke depan, hasilnya diteruskan ke "Menyapu dari kiri ke kanan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mengurutkan kejadian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mengurutkan kejadian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam algoritma sapuan garis. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tripel Pythagoras pada segitiga siku-siku, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Menyapu dari kiri ke kanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyapu dari kiri ke kanan secara tepat dalam rangkaian algoritma sapuan garis. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyapu dari kiri ke kanan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyapu dari kiri ke kanan dalam algoritma sapuan garis</li>
    <li>Kerangka: geometri bola Riemann dan sajian proyektif dua-titik-hilang; kerangka kerja terkait: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyapu dari kiri ke kanan sebagaimana dirumuskan pakem cabang Geometri: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Unsur istilah yang menyusunnya (menyapu dari kiri ke kanan) diurai lebih dulu, sebab kekeliruan pada algoritma sapuan garis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyapu dari kiri ke kanan diringkas oleh pakem cabang berikut: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyapu dari kiri ke kanan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyapu dari kiri ke kanan dari awal sampai akhir: rumusan soal, penerapan pakem konstruksi berjangka-penggaris serta GPS trilaterasi pada menyapu dari kiri ke kanan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyapu dari kiri ke kanan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyapu dari kiri ke kanan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini algoritma sapuan garis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mengurutkan kejadian") dan subbab berikutnya ("Contoh kejadian sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mengurutkan kejadian" sebagai bekal masuk; tanpa bekal itu, menyapu dari kiri ke kanan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh kejadian sederhana", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyapu dari kiri ke kanan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyapu dari kiri ke kanan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam algoritma sapuan garis. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Contoh kejadian sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kejadian sederhana secara tepat dalam rangkaian algoritma sapuan garis. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kejadian sederhana dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kejadian sederhana dalam algoritma sapuan garis</li>
    <li>Kerangka: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang; dimensi hitung terkait: tripel Pythagoras pada segitiga siku-siku</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kejadian sederhana dipahami mengikuti pakem cabang Geometri — unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Unsur istilah yang menyusunnya (contoh kejadian sederhana) diurai lebih dulu, sebab kekeliruan pada algoritma sapuan garis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kejadian sederhana bertumpu pada pakem cabang ini: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kejadian sederhana dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi algoritma sapuan garis diambil kasus yang memuat contoh kejadian sederhana, lalu contoh kejadian sederhana dikerjakan mengikuti pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kejadian sederhana dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kejadian sederhana harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam algoritma sapuan garis. Ruang subbab sebelumnya ("Menyapu dari kiri ke kanan") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyapu dari kiri ke kanan" sebagai bekal masuk; tanpa bekal itu, contoh kejadian sederhana kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan algoritma sapuan garis dengan pakem lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh kejadian sederhana, kekeliruan khas pembaca adalah tertukar antara contoh kejadian sederhana dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian algoritma sapuan garis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam algoritma sapuan garis</li>
    <li>Kerangka: syarat berpenyiku 90 derajat dan berpelurus 180 derajat; kerangka kerja terkait: tripel Pythagoras pada segitiga siku-siku</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Geometri — geometri bola Riemann dan sajian proyektif dua-titik-hilang. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di algoritma sapuan garis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi algoritma sapuan garis diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem fraktal Sierpinski dan Koch serta isometri determinan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam algoritma sapuan garis. Ruang subbab sebelumnya ("Contoh kejadian sederhana") dan subbab berikutnya ("Latihan menuliskan langkah algoritme") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kejadian sederhana" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menuliskan langkah algoritme", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan algoritma sapuan garis dengan pakem konstruksi berjangka-penggaris serta GPS trilaterasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa hasil, kekeliruan khas pembaca adalah tertukar antara memeriksa hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menuliskan langkah algoritme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menuliskan langkah algoritme secara tepat dalam rangkaian algoritma sapuan garis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menuliskan langkah algoritme — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menuliskan langkah algoritme dalam algoritma sapuan garis</li>
    <li>Kerangka: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; dimensi hitung terkait: tripel Pythagoras pada segitiga siku-siku</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menuliskan langkah algoritme, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Pembaca dikenalkan pada kosakata pokoknya — latihan menuliskan langkah algoritme — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di algoritma sapuan garis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menuliskan langkah algoritme.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menuliskan langkah algoritme, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang algoritma sapuan garis yang memuat latihan menuliskan langkah algoritme: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat diterapkan pada latihan menuliskan langkah algoritme baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menuliskan langkah algoritme diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menuliskan langkah algoritme, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam algoritma sapuan garis. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, latihan menuliskan langkah algoritme kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal algoritma sapuan garis untuk dipakai pada bab berikutnya, "Jarak titik ke segmen garis". Pada peta cabang Geometri, pokok ini bertumpu pada pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menuliskan langkah algoritme ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Jarak titik ke segmen garis</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui proyeksi pada segmen; Memeriksa letak proyeksi; Contoh titik di luar segmen; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan jarak titik ke segmen garis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Proyeksi pada segmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan proyeksi pada segmen secara tepat dalam rangkaian jarak titik ke segmen garis. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok proyeksi pada segmen tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok proyeksi pada segmen dalam jarak titik ke segmen garis</li>
    <li>Kerangka: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur; dimensi hitung terkait: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah proyeksi pada segmen, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Istilah penyusunnya — proyeksi pada segmen — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam jarak titik ke segmen garis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks proyeksi pada segmen.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada proyeksi pada segmen, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang jarak titik ke segmen garis yang memuat proyeksi pada segmen: diketahui dan ditanyakan ditulis lebih dulu, pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur diterapkan pada proyeksi pada segmen baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada proyeksi pada segmen diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada proyeksi pada segmen, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam jarak titik ke segmen garis. Ruang subbab berikutnya ("Memeriksa letak proyeksi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, proyeksi pada segmen meletakkan bekal bagi seluruh rangkaian jarak titik ke segmen garis. Ke depan, hasilnya diteruskan ke "Memeriksa letak proyeksi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada proyeksi pada segmen ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa letak proyeksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa letak proyeksi secara tepat dalam rangkaian jarak titik ke segmen garis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa letak proyeksi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa letak proyeksi dalam jarak titik ke segmen garis</li>
    <li>Kerangka: tripel Pythagoras pada segitiga siku-siku; kerangka kerja terkait: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa letak proyeksi, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Pembaca dikenalkan pada kosakata pokoknya — memeriksa letak proyeksi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di jarak titik ke segmen garis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa letak proyeksi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa letak proyeksi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang jarak titik ke segmen garis yang memuat memeriksa letak proyeksi: diketahui dan ditanyakan ditulis lebih dulu, pakem konstruksi berjangka-penggaris serta GPS trilaterasi diterapkan pada memeriksa letak proyeksi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa letak proyeksi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa letak proyeksi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam jarak titik ke segmen garis. Ruang subbab sebelumnya ("Proyeksi pada segmen") dan subbab berikutnya ("Contoh titik di luar segmen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Proyeksi pada segmen" sebagai bekal masuk; tanpa bekal itu, memeriksa letak proyeksi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh titik di luar segmen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem tripel Pythagoras pada segitiga siku-siku dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Contoh titik di luar segmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh titik di luar segmen secara tepat dalam rangkaian jarak titik ke segmen garis. Pada akhir subbab, pembaca sanggup membedakan contoh titik di luar segmen dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam jarak titik ke segmen garis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh titik di luar segmen dalam jarak titik ke segmen garis</li>
    <li>Kerangka: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1; dimensi hitung terkait: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh titik di luar segmen, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Pembaca dikenalkan pada kosakata pokoknya — contoh titik di luar segmen — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di jarak titik ke segmen garis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh titik di luar segmen.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh titik di luar segmen, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang jarak titik ke segmen garis yang memuat contoh titik di luar segmen: diketahui dan ditanyakan ditulis lebih dulu, pakem fraktal Sierpinski dan Koch serta isometri determinan diterapkan pada contoh titik di luar segmen baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh titik di luar segmen diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh titik di luar segmen, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam jarak titik ke segmen garis. Ruang subbab sebelumnya ("Memeriksa letak proyeksi") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa letak proyeksi" sebagai bekal masuk; tanpa bekal itu, contoh titik di luar segmen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh titik di luar segmen ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian jarak titik ke segmen garis. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam jarak titik ke segmen garis</li>
    <li>Kerangka: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik; kerangka kerja terkait: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada jarak titik ke segmen garis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam jarak titik ke segmen garis. Ruang subbab sebelumnya ("Contoh titik di luar segmen") dan subbab berikutnya ("Memeriksa hasil dengan gambar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh titik di luar segmen" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil dengan gambar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa hasil dengan gambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil dengan gambar secara tepat dalam rangkaian jarak titik ke segmen garis. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dengan gambar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dengan gambar dalam jarak titik ke segmen garis</li>
    <li>Kerangka: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x); dimensi hitung terkait: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dengan gambar dipahami mengikuti pakem cabang Geometri — lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Istilah penyusunnya — memeriksa hasil dengan gambar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam jarak titik ke segmen garis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil dengan gambar bertumpu pada pakem cabang ini: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan gambar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi jarak titik ke segmen garis diambil kasus yang memuat memeriksa hasil dengan gambar, lalu memeriksa hasil dengan gambar dikerjakan mengikuti pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dengan gambar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil dengan gambar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam jarak titik ke segmen garis. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil dengan gambar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal jarak titik ke segmen garis untuk dipakai pada bab berikutnya, "Perpotongan dua segmen". Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan jarak titik ke segmen garis dengan pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Perpotongan dua segmen</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui uji orientasi empat titik; Kasus bersilangan; Kasus bersinggungan; Contoh gambar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perpotongan dua segmen sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Uji orientasi empat titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji orientasi empat titik secara tepat dalam rangkaian perpotongan dua segmen. Pada akhir subbab, pembaca sanggup membedakan uji orientasi empat titik dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perpotongan dua segmen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok uji orientasi empat titik dalam perpotongan dua segmen</li>
    <li>Kerangka: konstruksi berjangka-penggaris serta GPS trilaterasi; dimensi hitung terkait: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti uji orientasi empat titik sebagaimana dirumuskan pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Pembaca dikenalkan pada kosakata pokoknya — uji orientasi empat titik — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perpotongan dua segmen, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur uji orientasi empat titik diringkas oleh pakem cabang berikut: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi uji orientasi empat titik pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus uji orientasi empat titik dari awal sampai akhir: rumusan soal, penerapan pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k pada uji orientasi empat titik, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data uji orientasi empat titik yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang uji orientasi empat titik dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perpotongan dua segmen. Ruang subbab berikutnya ("Kasus bersilangan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, uji orientasi empat titik meletakkan bekal bagi seluruh rangkaian perpotongan dua segmen. Ke depan, hasilnya diteruskan ke "Kasus bersilangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil uji orientasi empat titik sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada uji orientasi empat titik rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perpotongan dua segmen. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Kasus bersilangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kasus bersilangan secara tepat dalam rangkaian perpotongan dua segmen. Pada akhir subbab, pembaca sanggup membedakan kasus bersilangan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perpotongan dua segmen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kasus bersilangan dalam perpotongan dua segmen</li>
    <li>Kerangka: fraktal Sierpinski dan Koch serta isometri determinan; kerangka kerja terkait: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kasus bersilangan, dibaca persis dalam pakem cabang Geometri: tripel Pythagoras pada segitiga siku-siku. Pembaca dikenalkan pada kosakata pokoknya — kasus bersilangan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perpotongan dua segmen, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: geometri bola Riemann dan sajian proyektif dua-titik-hilang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kasus bersilangan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kasus bersilangan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perpotongan dua segmen yang memuat kasus bersilangan: diketahui dan ditanyakan ditulis lebih dulu, pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1 diterapkan pada kasus bersilangan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kasus bersilangan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kasus bersilangan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perpotongan dua segmen. Ruang subbab sebelumnya ("Uji orientasi empat titik") dan subbab berikutnya ("Kasus bersinggungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Uji orientasi empat titik" sebagai bekal masuk; tanpa bekal itu, kasus bersilangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kasus bersinggungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Kasus bersinggungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kasus bersinggungan secara tepat dalam rangkaian perpotongan dua segmen. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kasus bersinggungan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kasus bersinggungan dalam perpotongan dua segmen</li>
    <li>Kerangka: geometri bola Riemann dan sajian proyektif dua-titik-hilang; dimensi hitung terkait: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kasus bersinggungan dipahami mengikuti pakem cabang Geometri — kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Pembaca dikenalkan pada kosakata pokoknya — kasus bersinggungan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perpotongan dua segmen, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kasus bersinggungan bertumpu pada pakem cabang ini: syarat berpenyiku 90 derajat dan berpelurus 180 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kasus bersinggungan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perpotongan dua segmen diambil kasus yang memuat kasus bersinggungan, lalu kasus bersinggungan dikerjakan mengikuti pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kasus bersinggungan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kasus bersinggungan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perpotongan dua segmen. Ruang subbab sebelumnya ("Kasus bersilangan") dan subbab berikutnya ("Contoh gambar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kasus bersilangan" sebagai bekal masuk; tanpa bekal itu, kasus bersinggungan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh gambar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan perpotongan dua segmen dengan pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kasus bersinggungan, kekeliruan khas pembaca adalah tertukar antara kasus bersinggungan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Contoh gambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh gambar secara tepat dalam rangkaian perpotongan dua segmen. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh gambar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh gambar dalam perpotongan dua segmen</li>
    <li>Kerangka: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang; kerangka kerja terkait: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh gambar, dibaca persis dalam pakem cabang Geometri: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Unsur istilah yang menyusunnya (contoh gambar) diurai lebih dulu, sebab kekeliruan pada perpotongan dua segmen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: syarat berpenyiku 90 derajat dan berpelurus 180 derajat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh gambar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh gambar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perpotongan dua segmen yang memuat contoh gambar: diketahui dan ditanyakan ditulis lebih dulu, pakem tripel Pythagoras pada segitiga siku-siku diterapkan pada contoh gambar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh gambar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh gambar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perpotongan dua segmen. Ruang subbab sebelumnya ("Kasus bersinggungan") dan subbab berikutnya ("Menaksir waktu proses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kasus bersinggungan" sebagai bekal masuk; tanpa bekal itu, contoh gambar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menaksir waktu proses", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh gambar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (syarat berpenyiku 90 derajat dan berpelurus 180 derajat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir waktu proses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menaksir waktu proses secara tepat dalam rangkaian perpotongan dua segmen. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menaksir waktu proses — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menaksir waktu proses dalam perpotongan dua segmen</li>
    <li>Kerangka: syarat berpenyiku 90 derajat dan berpelurus 180 derajat; dimensi hitung terkait: konstruksi berjangka-penggaris serta GPS trilaterasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menaksir waktu proses sebagaimana dirumuskan pakem cabang Geometri: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Istilah penyusunnya — menaksir waktu proses — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perpotongan dua segmen. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menaksir waktu proses diringkas oleh pakem cabang berikut: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menaksir waktu proses pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menaksir waktu proses dari awal sampai akhir: rumusan soal, penerapan pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat pada menaksir waktu proses, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menaksir waktu proses yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menaksir waktu proses dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perpotongan dua segmen dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh gambar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh gambar" sebagai bekal masuk; tanpa bekal itu, menaksir waktu proses kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perpotongan dua segmen untuk dipakai pada bab berikutnya, "Pembagian dan pemotongan poligon". Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menaksir waktu proses sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menaksir waktu proses rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perpotongan dua segmen. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pembagian dan pemotongan poligon</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui memotong poligon dengan garis; Menghitung titik potong; Contoh segi empat; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pembagian dan pemotongan poligon sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Memotong poligon dengan garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memotong poligon dengan garis secara tepat dalam rangkaian pembagian dan pemotongan poligon. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memotong poligon dengan garis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memotong poligon dengan garis dalam pembagian dan pemotongan poligon</li>
    <li>Kerangka: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; dimensi hitung terkait: konstruksi berjangka-penggaris serta GPS trilaterasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memotong poligon dengan garis, dibaca persis dalam pakem cabang Geometri: syarat berpenyiku 90 derajat dan berpelurus 180 derajat. Unsur istilah yang menyusunnya (memotong poligon dengan garis) diurai lebih dulu, sebab kekeliruan pada pembagian dan pemotongan poligon umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: konstruksi berjangka-penggaris serta GPS trilaterasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memotong poligon dengan garis.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memotong poligon dengan garis, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pembagian dan pemotongan poligon yang memuat memotong poligon dengan garis: diketahui dan ditanyakan ditulis lebih dulu, pakem tripel Pythagoras pada segitiga siku-siku diterapkan pada memotong poligon dengan garis baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memotong poligon dengan garis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memotong poligon dengan garis, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pembagian dan pemotongan poligon. Ruang subbab berikutnya ("Menghitung titik potong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, memotong poligon dengan garis meletakkan bekal bagi seluruh rangkaian pembagian dan pemotongan poligon. Ke depan, hasilnya diteruskan ke "Menghitung titik potong", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung titik potong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung titik potong secara tepat dalam rangkaian pembagian dan pemotongan poligon. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menghitung titik potong — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghitung titik potong dalam pembagian dan pemotongan poligon</li>
    <li>Kerangka: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur; kerangka kerja terkait: konstruksi berjangka-penggaris serta GPS trilaterasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menghitung titik potong, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Unsur istilah yang menyusunnya (menghitung titik potong) diurai lebih dulu, sebab kekeliruan pada pembagian dan pemotongan poligon umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menghitung titik potong.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menghitung titik potong, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pembagian dan pemotongan poligon yang memuat menghitung titik potong: diketahui dan ditanyakan ditulis lebih dulu, pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1 diterapkan pada menghitung titik potong baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menghitung titik potong diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menghitung titik potong, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pembagian dan pemotongan poligon. Ruang subbab sebelumnya ("Memotong poligon dengan garis") dan subbab berikutnya ("Contoh segi empat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memotong poligon dengan garis" sebagai bekal masuk; tanpa bekal itu, menghitung titik potong kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh segi empat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menghitung titik potong ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Contoh segi empat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh segi empat secara tepat dalam rangkaian pembagian dan pemotongan poligon. Pada akhir subbab, pembaca sanggup membedakan contoh segi empat dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pembagian dan pemotongan poligon.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh segi empat dalam pembagian dan pemotongan poligon</li>
    <li>Kerangka: tripel Pythagoras pada segitiga siku-siku; dimensi hitung terkait: fraktal Sierpinski dan Koch serta isometri determinan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh segi empat, dibaca persis dalam pakem cabang Geometri: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Pembaca dikenalkan pada kosakata pokoknya — contoh segi empat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pembagian dan pemotongan poligon, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh segi empat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh segi empat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pembagian dan pemotongan poligon yang memuat contoh segi empat: diketahui dan ditanyakan ditulis lebih dulu, pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang diterapkan pada contoh segi empat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh segi empat diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh segi empat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pembagian dan pemotongan poligon dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menghitung titik potong") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menghitung titik potong" sebagai bekal masuk; tanpa bekal itu, contoh segi empat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh segi empat ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian pembagian dan pemotongan poligon. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam pembagian dan pemotongan poligon</li>
    <li>Kerangka: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1; kerangka kerja terkait: fraktal Sierpinski dan Koch serta isometri determinan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Geometri: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pembagian dan pemotongan poligon. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pembagian dan pemotongan poligon yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pembagian dan pemotongan poligon dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh segi empat") dan subbab berikutnya ("Latihan menuliskan langkah algoritme") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh segi empat" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menuliskan langkah algoritme", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menuliskan langkah algoritme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menuliskan langkah algoritme secara tepat dalam rangkaian pembagian dan pemotongan poligon. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menuliskan langkah algoritme dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menuliskan langkah algoritme dalam pembagian dan pemotongan poligon</li>
    <li>Kerangka: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik; dimensi hitung terkait: fraktal Sierpinski dan Koch serta isometri determinan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menuliskan langkah algoritme, dibaca persis dalam pakem cabang Geometri: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x). Unsur istilah yang menyusunnya (latihan menuliskan langkah algoritme) diurai lebih dulu, sebab kekeliruan pada pembagian dan pemotongan poligon umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menuliskan langkah algoritme.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menuliskan langkah algoritme, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pembagian dan pemotongan poligon yang memuat latihan menuliskan langkah algoritme: diketahui dan ditanyakan ditulis lebih dulu, pakem fraktal Sierpinski dan Koch serta isometri determinan diterapkan pada latihan menuliskan langkah algoritme baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menuliskan langkah algoritme diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menuliskan langkah algoritme, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pembagian dan pemotongan poligon dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, latihan menuliskan langkah algoritme kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pembagian dan pemotongan poligon untuk dipakai pada bab berikutnya, "Triangulasi poligon sederhana". Pada peta cabang Geometri, pokok ini bertumpu pada pakem lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menuliskan langkah algoritme ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Triangulasi poligon sederhana</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui memecah menjadi segitiga; Memilih diagonal layak; Contoh poligon cembung; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan triangulasi poligon sederhana sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Memecah menjadi segitiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memecah menjadi segitiga secara tepat dalam rangkaian triangulasi poligon sederhana. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memecah menjadi segitiga — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memecah menjadi segitiga dalam triangulasi poligon sederhana</li>
    <li>Kerangka: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x); dimensi hitung terkait: geometri bola Riemann dan sajian proyektif dua-titik-hilang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memecah menjadi segitiga dipahami mengikuti pakem cabang Geometri — tripel Pythagoras pada segitiga siku-siku. Pembaca dikenalkan pada kosakata pokoknya — memecah menjadi segitiga — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di triangulasi poligon sederhana, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memecah menjadi segitiga bertumpu pada pakem cabang ini: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memecah menjadi segitiga dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi triangulasi poligon sederhana diambil kasus yang memuat memecah menjadi segitiga, lalu memecah menjadi segitiga dikerjakan mengikuti pakem translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memecah menjadi segitiga dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memecah menjadi segitiga harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini triangulasi poligon sederhana dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memilih diagonal layak") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, memecah menjadi segitiga meletakkan bekal bagi seluruh rangkaian triangulasi poligon sederhana. Ke depan, hasilnya diteruskan ke "Memilih diagonal layak", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan triangulasi poligon sederhana dengan pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memecah menjadi segitiga, kekeliruan khas pembaca adalah tertukar antara memecah menjadi segitiga dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Memilih diagonal layak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memilih diagonal layak secara tepat dalam rangkaian triangulasi poligon sederhana. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memilih diagonal layak dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memilih diagonal layak dalam triangulasi poligon sederhana</li>
    <li>Kerangka: konstruksi berjangka-penggaris serta GPS trilaterasi; kerangka kerja terkait: geometri bola Riemann dan sajian proyektif dua-titik-hilang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memilih diagonal layak, dibaca persis dalam pakem cabang Geometri: konstruksi berjangka-penggaris serta GPS trilaterasi. Istilah penyusunnya — memilih diagonal layak — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam triangulasi poligon sederhana. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: syarat berpenyiku 90 derajat dan berpelurus 180 derajat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memilih diagonal layak.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memilih diagonal layak, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang triangulasi poligon sederhana yang memuat memilih diagonal layak: diketahui dan ditanyakan ditulis lebih dulu, pakem lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik diterapkan pada memilih diagonal layak baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memilih diagonal layak diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memilih diagonal layak, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam triangulasi poligon sederhana. Ruang subbab sebelumnya ("Memecah menjadi segitiga") dan subbab berikutnya ("Contoh poligon cembung") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memecah menjadi segitiga" sebagai bekal masuk; tanpa bekal itu, memilih diagonal layak kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh poligon cembung", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem fraktal Sierpinski dan Koch serta isometri determinan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memilih diagonal layak ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (syarat berpenyiku 90 derajat dan berpelurus 180 derajat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Contoh poligon cembung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh poligon cembung secara tepat dalam rangkaian triangulasi poligon sederhana. Pada akhir subbab, pembaca sanggup membedakan contoh poligon cembung dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam triangulasi poligon sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh poligon cembung dalam triangulasi poligon sederhana</li>
    <li>Kerangka: fraktal Sierpinski dan Koch serta isometri determinan; dimensi hitung terkait: geometri bola Riemann dan sajian proyektif dua-titik-hilang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh poligon cembung sebagaimana dirumuskan pakem cabang Geometri: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Unsur istilah yang menyusunnya (contoh poligon cembung) diurai lebih dulu, sebab kekeliruan pada triangulasi poligon sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh poligon cembung diringkas oleh pakem cabang berikut: syarat berpenyiku 90 derajat dan berpelurus 180 derajat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh poligon cembung pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh poligon cembung dari awal sampai akhir: rumusan soal, penerapan pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1 pada contoh poligon cembung, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh poligon cembung yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh poligon cembung dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam triangulasi poligon sederhana. Ruang subbab sebelumnya ("Memilih diagonal layak") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memilih diagonal layak" sebagai bekal masuk; tanpa bekal itu, contoh poligon cembung kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem konstruksi berjangka-penggaris serta GPS trilaterasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh poligon cembung sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh poligon cembung rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam triangulasi poligon sederhana. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian triangulasi poligon sederhana. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam triangulasi poligon sederhana</li>
    <li>Kerangka: geometri bola Riemann dan sajian proyektif dua-titik-hilang; kerangka kerja terkait: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Geometri — gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada triangulasi poligon sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: fraktal Sierpinski dan Koch serta isometri determinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi triangulasi poligon sederhana diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam triangulasi poligon sederhana. Ruang subbab sebelumnya ("Contoh poligon cembung") dan subbab berikutnya ("Memeriksa hasil dengan gambar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh poligon cembung" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil dengan gambar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan triangulasi poligon sederhana dengan pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa hasil dengan gambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil dengan gambar secara tepat dalam rangkaian triangulasi poligon sederhana. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil dengan gambar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dengan gambar dalam triangulasi poligon sederhana</li>
    <li>Kerangka: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang; dimensi hitung terkait: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil dengan gambar, dibaca persis dalam pakem cabang Geometri: tripel Pythagoras pada segitiga siku-siku. Istilah penyusunnya — memeriksa hasil dengan gambar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam triangulasi poligon sederhana. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil dengan gambar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil dengan gambar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang triangulasi poligon sederhana yang memuat memeriksa hasil dengan gambar: diketahui dan ditanyakan ditulis lebih dulu, pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1 diterapkan pada memeriksa hasil dengan gambar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil dengan gambar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil dengan gambar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam triangulasi poligon sederhana. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil dengan gambar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal triangulasi poligon sederhana untuk dipakai pada bab berikutnya, "Grafik dan mesh dua dimensi". Pada peta cabang Geometri, pokok ini bertumpu pada pakem konstruksi berjangka-penggaris serta GPS trilaterasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Grafik dan mesh dua dimensi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui titik dan sisi; Sisi; Segitiga sebagai sel; Contoh mesh sederhana. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan grafik dan mesh dua dimensi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Titik dan sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan titik dan sisi secara tepat dalam rangkaian grafik dan mesh dua dimensi. Pada akhir subbab, pembaca sanggup membedakan titik dari sisi dan memilih pendekatan yang tepat untuk masing-masing di dalam grafik dan mesh dua dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok titik dalam grafik dan mesh dua dimensi</li>
    <li>Pokok sisi pada subbab ini</li>
    <li>Kerangka: syarat berpenyiku 90 derajat dan berpelurus 180 derajat; dimensi hitung terkait: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah titik dan sisi, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Pembaca dikenalkan pada kosakata pokoknya — titik; sisi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di grafik dan mesh dua dimensi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks titik dan sisi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada titik dan sisi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang grafik dan mesh dua dimensi yang memuat titik: diketahui dan ditanyakan ditulis lebih dulu, pakem tripel Pythagoras pada segitiga siku-siku diterapkan pada titik dan sisi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada titik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada titik dan sisi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini grafik dan mesh dua dimensi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Sisi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, titik dan sisi meletakkan bekal bagi seluruh rangkaian grafik dan mesh dua dimensi. Ke depan, hasilnya diteruskan ke "Sisi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada titik dan sisi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sisi secara tepat dalam rangkaian grafik dan mesh dua dimensi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sisi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sisi dalam grafik dan mesh dua dimensi</li>
    <li>Kerangka: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; kerangka kerja terkait: syarat berpenyiku 90 derajat dan berpelurus 180 derajat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sisi, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Unsur istilah yang menyusunnya (sisi) diurai lebih dulu, sebab kekeliruan pada grafik dan mesh dua dimensi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sisi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sisi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang grafik dan mesh dua dimensi yang memuat sisi: diketahui dan ditanyakan ditulis lebih dulu, pakem tripel Pythagoras pada segitiga siku-siku diterapkan pada sisi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sisi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sisi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam grafik dan mesh dua dimensi. Ruang subbab sebelumnya ("Titik dan sisi") dan subbab berikutnya ("Segitiga sebagai sel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Titik dan sisi" sebagai bekal masuk; tanpa bekal itu, sisi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Segitiga sebagai sel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sisi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Segitiga sebagai sel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan segitiga sebagai sel secara tepat dalam rangkaian grafik dan mesh dua dimensi. Pada akhir subbab, pembaca sanggup membedakan segitiga sebagai sel dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam grafik dan mesh dua dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok segitiga sebagai sel dalam grafik dan mesh dua dimensi</li>
    <li>Kerangka: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur; dimensi hitung terkait: syarat berpenyiku 90 derajat dan berpelurus 180 derajat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: segitiga sebagai sel dipahami mengikuti pakem cabang Geometri — tripel Pythagoras pada segitiga siku-siku. Unsur istilah yang menyusunnya (segitiga sebagai sel) diurai lebih dulu, sebab kekeliruan pada grafik dan mesh dua dimensi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada segitiga sebagai sel bertumpu pada pakem cabang ini: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal segitiga sebagai sel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi grafik dan mesh dua dimensi diambil kasus yang memuat segitiga sebagai sel, lalu segitiga sebagai sel dikerjakan mengikuti pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data segitiga sebagai sel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga segitiga sebagai sel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini grafik dan mesh dua dimensi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sisi") dan subbab berikutnya ("Contoh mesh sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sisi" sebagai bekal masuk; tanpa bekal itu, segitiga sebagai sel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh mesh sederhana", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan grafik dan mesh dua dimensi dengan pakem konstruksi berjangka-penggaris serta GPS trilaterasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada segitiga sebagai sel, kekeliruan khas pembaca adalah tertukar antara segitiga sebagai sel dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Contoh mesh sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh mesh sederhana secara tepat dalam rangkaian grafik dan mesh dua dimensi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh mesh sederhana — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh mesh sederhana dalam grafik dan mesh dua dimensi</li>
    <li>Kerangka: tripel Pythagoras pada segitiga siku-siku; kerangka kerja terkait: syarat berpenyiku 90 derajat dan berpelurus 180 derajat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh mesh sederhana dipahami mengikuti pakem cabang Geometri — unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Pembaca dikenalkan pada kosakata pokoknya — contoh mesh sederhana — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di grafik dan mesh dua dimensi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh mesh sederhana bertumpu pada pakem cabang ini: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh mesh sederhana dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi grafik dan mesh dua dimensi diambil kasus yang memuat contoh mesh sederhana, lalu contoh mesh sederhana dikerjakan mengikuti pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh mesh sederhana dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh mesh sederhana harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam grafik dan mesh dua dimensi. Ruang subbab sebelumnya ("Segitiga sebagai sel") dan subbab berikutnya ("Memeriksa keterhubungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Segitiga sebagai sel" sebagai bekal masuk; tanpa bekal itu, contoh mesh sederhana kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa keterhubungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan grafik dan mesh dua dimensi dengan pakem konstruksi berjangka-penggaris serta GPS trilaterasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh mesh sederhana, kekeliruan khas pembaca adalah tertukar antara contoh mesh sederhana dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa keterhubungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa keterhubungan secara tepat dalam rangkaian grafik dan mesh dua dimensi. Pada akhir subbab, pembaca sanggup membedakan memeriksa keterhubungan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam grafik dan mesh dua dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa keterhubungan dalam grafik dan mesh dua dimensi</li>
    <li>Kerangka: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1; dimensi hitung terkait: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa keterhubungan, dibaca persis dalam pakem cabang Geometri: konstruksi berjangka-penggaris serta GPS trilaterasi. Unsur istilah yang menyusunnya (memeriksa keterhubungan) diurai lebih dulu, sebab kekeliruan pada grafik dan mesh dua dimensi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: fraktal Sierpinski dan Koch serta isometri determinan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa keterhubungan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa keterhubungan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang grafik dan mesh dua dimensi yang memuat memeriksa keterhubungan: diketahui dan ditanyakan ditulis lebih dulu, pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang diterapkan pada memeriksa keterhubungan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa keterhubungan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa keterhubungan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam grafik dan mesh dua dimensi. Ruang subbab sebelumnya ("Contoh mesh sederhana") dan subbab berikutnya ("Menaksir waktu proses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh mesh sederhana" sebagai bekal masuk; tanpa bekal itu, memeriksa keterhubungan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menaksir waktu proses", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Menaksir waktu proses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menaksir waktu proses secara tepat dalam rangkaian grafik dan mesh dua dimensi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menaksir waktu proses dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menaksir waktu proses dalam grafik dan mesh dua dimensi</li>
    <li>Kerangka: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik; kerangka kerja terkait: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menaksir waktu proses, dibaca persis dalam pakem cabang Geometri: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Pembaca dikenalkan pada kosakata pokoknya — menaksir waktu proses — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di grafik dan mesh dua dimensi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menaksir waktu proses.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menaksir waktu proses, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang grafik dan mesh dua dimensi yang memuat menaksir waktu proses: diketahui dan ditanyakan ditulis lebih dulu, pakem tripel Pythagoras pada segitiga siku-siku diterapkan pada menaksir waktu proses baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menaksir waktu proses diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menaksir waktu proses, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam grafik dan mesh dua dimensi. Ruang subbab sebelumnya ("Memeriksa keterhubungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa keterhubungan" sebagai bekal masuk; tanpa bekal itu, menaksir waktu proses kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal grafik dan mesh dua dimensi untuk dipakai pada bab berikutnya, "Transformasi pada grafik komputer". Pada peta cabang Geometri, pokok ini bertumpu pada pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menaksir waktu proses ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Transformasi pada grafik komputer</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui matriks transformasi; Urutan pengerjaan; Contoh geser dan putar; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan transformasi pada grafik komputer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Matriks transformasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan matriks transformasi secara tepat dalam rangkaian transformasi pada grafik komputer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai matriks transformasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok matriks transformasi dalam transformasi pada grafik komputer</li>
    <li>Kerangka: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x); dimensi hitung terkait: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah matriks transformasi, dibaca persis dalam pakem cabang Geometri: konstruksi berjangka-penggaris serta GPS trilaterasi. Unsur istilah yang menyusunnya (matriks transformasi) diurai lebih dulu, sebab kekeliruan pada transformasi pada grafik komputer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks matriks transformasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada matriks transformasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang transformasi pada grafik komputer yang memuat matriks transformasi: diketahui dan ditanyakan ditulis lebih dulu, pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang diterapkan pada matriks transformasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada matriks transformasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada matriks transformasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam transformasi pada grafik komputer. Ruang subbab berikutnya ("Urutan pengerjaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, matriks transformasi meletakkan bekal bagi seluruh rangkaian transformasi pada grafik komputer. Ke depan, hasilnya diteruskan ke "Urutan pengerjaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem fraktal Sierpinski dan Koch serta isometri determinan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada matriks transformasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Urutan pengerjaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan urutan pengerjaan secara tepat dalam rangkaian transformasi pada grafik komputer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok urutan pengerjaan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok urutan pengerjaan dalam transformasi pada grafik komputer</li>
    <li>Kerangka: konstruksi berjangka-penggaris serta GPS trilaterasi; kerangka kerja terkait: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti urutan pengerjaan sebagaimana dirumuskan pakem cabang Geometri: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1. Istilah penyusunnya — urutan pengerjaan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam transformasi pada grafik komputer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur urutan pengerjaan diringkas oleh pakem cabang berikut: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi urutan pengerjaan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus urutan pengerjaan dari awal sampai akhir: rumusan soal, penerapan pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang pada urutan pengerjaan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data urutan pengerjaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang urutan pengerjaan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam transformasi pada grafik komputer. Ruang subbab sebelumnya ("Matriks transformasi") dan subbab berikutnya ("Contoh geser dan putar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Matriks transformasi" sebagai bekal masuk; tanpa bekal itu, urutan pengerjaan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh geser dan putar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem konstruksi berjangka-penggaris serta GPS trilaterasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil urutan pengerjaan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Contoh geser dan putar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh geser dan putar secara tepat dalam rangkaian transformasi pada grafik komputer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh geser tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh geser dalam transformasi pada grafik komputer</li>
    <li>Pokok putar pada subbab ini</li>
    <li>Kerangka: fraktal Sierpinski dan Koch serta isometri determinan; dimensi hitung terkait: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh geser dan putar, dibaca persis dalam pakem cabang Geometri: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Istilah penyusunnya — contoh geser; putar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam transformasi pada grafik komputer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh geser dan putar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh geser dan putar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang transformasi pada grafik komputer yang memuat contoh geser: diketahui dan ditanyakan ditulis lebih dulu, pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang diterapkan pada contoh geser dan putar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh geser diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh geser dan putar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam transformasi pada grafik komputer. Ruang subbab sebelumnya ("Urutan pengerjaan") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Urutan pengerjaan" sebagai bekal masuk; tanpa bekal itu, contoh geser dan putar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh geser dan putar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian transformasi pada grafik komputer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam transformasi pada grafik komputer</li>
    <li>Kerangka: geometri bola Riemann dan sajian proyektif dua-titik-hilang; kerangka kerja terkait: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Geometri: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam transformasi pada grafik komputer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang transformasi pada grafik komputer yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1 diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam transformasi pada grafik komputer. Ruang subbab sebelumnya ("Contoh geser dan putar") dan subbab berikutnya ("Latihan menuliskan langkah algoritme") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh geser dan putar" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menuliskan langkah algoritme", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem tripel Pythagoras pada segitiga siku-siku dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menuliskan langkah algoritme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menuliskan langkah algoritme secara tepat dalam rangkaian transformasi pada grafik komputer. Pada akhir subbab, pembaca sanggup membedakan latihan menuliskan langkah algoritme dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam transformasi pada grafik komputer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menuliskan langkah algoritme dalam transformasi pada grafik komputer</li>
    <li>Kerangka: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang; dimensi hitung terkait: tripel Pythagoras pada segitiga siku-siku</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menuliskan langkah algoritme, dibaca persis dalam pakem cabang Geometri: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Pembaca dikenalkan pada kosakata pokoknya — latihan menuliskan langkah algoritme — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di transformasi pada grafik komputer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menuliskan langkah algoritme.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menuliskan langkah algoritme, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang transformasi pada grafik komputer yang memuat latihan menuliskan langkah algoritme: diketahui dan ditanyakan ditulis lebih dulu, pakem fraktal Sierpinski dan Koch serta isometri determinan diterapkan pada latihan menuliskan langkah algoritme baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menuliskan langkah algoritme diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menuliskan langkah algoritme, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini transformasi pada grafik komputer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, latihan menuliskan langkah algoritme kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal transformasi pada grafik komputer untuk dipakai pada bab berikutnya, "Tampilan tiga dimensi dasar". Pada peta cabang Geometri, pokok ini bertumpu pada pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menuliskan langkah algoritme ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Tampilan tiga dimensi dasar</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui titik tiga koordinat; Proyeksi ke layar; Kedalaman tampak; Contoh kubus. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tampilan tiga dimensi dasar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Titik tiga koordinat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan titik tiga koordinat secara tepat dalam rangkaian tampilan tiga dimensi dasar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok titik tiga koordinat tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok titik tiga koordinat dalam tampilan tiga dimensi dasar</li>
    <li>Kerangka: syarat berpenyiku 90 derajat dan berpelurus 180 derajat; dimensi hitung terkait: tripel Pythagoras pada segitiga siku-siku</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah titik tiga koordinat, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Pembaca dikenalkan pada kosakata pokoknya — titik tiga koordinat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tampilan tiga dimensi dasar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: tripel Pythagoras pada segitiga siku-siku. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks titik tiga koordinat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada titik tiga koordinat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tampilan tiga dimensi dasar yang memuat titik tiga koordinat: diketahui dan ditanyakan ditulis lebih dulu, pakem konstruksi berjangka-penggaris serta GPS trilaterasi diterapkan pada titik tiga koordinat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada titik tiga koordinat diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada titik tiga koordinat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tampilan tiga dimensi dasar. Ruang subbab berikutnya ("Proyeksi ke layar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, titik tiga koordinat meletakkan bekal bagi seluruh rangkaian tampilan tiga dimensi dasar. Ke depan, hasilnya diteruskan ke "Proyeksi ke layar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Proyeksi ke layar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan proyeksi ke layar secara tepat dalam rangkaian tampilan tiga dimensi dasar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok proyeksi ke layar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok proyeksi ke layar dalam tampilan tiga dimensi dasar</li>
    <li>Kerangka: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; kerangka kerja terkait: tripel Pythagoras pada segitiga siku-siku</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti proyeksi ke layar sebagaimana dirumuskan pakem cabang Geometri: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Unsur istilah yang menyusunnya (proyeksi ke layar) diurai lebih dulu, sebab kekeliruan pada tampilan tiga dimensi dasar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur proyeksi ke layar diringkas oleh pakem cabang berikut: konstruksi berjangka-penggaris serta GPS trilaterasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi proyeksi ke layar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus proyeksi ke layar dari awal sampai akhir: rumusan soal, penerapan pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur pada proyeksi ke layar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data proyeksi ke layar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang proyeksi ke layar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tampilan tiga dimensi dasar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Titik tiga koordinat") dan subbab berikutnya ("Kedalaman tampak") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Titik tiga koordinat" sebagai bekal masuk; tanpa bekal itu, proyeksi ke layar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kedalaman tampak", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil proyeksi ke layar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Kedalaman tampak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kedalaman tampak secara tepat dalam rangkaian tampilan tiga dimensi dasar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kedalaman tampak dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kedalaman tampak dalam tampilan tiga dimensi dasar</li>
    <li>Kerangka: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur; dimensi hitung terkait: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kedalaman tampak dipahami mengikuti pakem cabang Geometri — syarat berpenyiku 90 derajat dan berpelurus 180 derajat. Pembaca dikenalkan pada kosakata pokoknya — kedalaman tampak — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tampilan tiga dimensi dasar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kedalaman tampak bertumpu pada pakem cabang ini: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kedalaman tampak dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tampilan tiga dimensi dasar diambil kasus yang memuat kedalaman tampak, lalu kedalaman tampak dikerjakan mengikuti pakem tripel Pythagoras pada segitiga siku-siku sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kedalaman tampak dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kedalaman tampak harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tampilan tiga dimensi dasar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Proyeksi ke layar") dan subbab berikutnya ("Contoh kubus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Proyeksi ke layar" sebagai bekal masuk; tanpa bekal itu, kedalaman tampak kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh kubus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan tampilan tiga dimensi dasar dengan pakem translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kedalaman tampak, kekeliruan khas pembaca adalah tertukar antara kedalaman tampak dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Contoh kubus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kubus secara tepat dalam rangkaian tampilan tiga dimensi dasar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kubus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kubus dalam tampilan tiga dimensi dasar</li>
    <li>Kerangka: tripel Pythagoras pada segitiga siku-siku; kerangka kerja terkait: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kubus dipahami mengikuti pakem cabang Geometri — postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Unsur istilah yang menyusunnya (contoh kubus) diurai lebih dulu, sebab kekeliruan pada tampilan tiga dimensi dasar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kubus bertumpu pada pakem cabang ini: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kubus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tampilan tiga dimensi dasar diambil kasus yang memuat contoh kubus, lalu contoh kubus dikerjakan mengikuti pakem translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kubus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kubus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tampilan tiga dimensi dasar. Ruang subbab sebelumnya ("Kedalaman tampak") dan subbab berikutnya ("Memeriksa hasil dengan gambar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kedalaman tampak" sebagai bekal masuk; tanpa bekal itu, contoh kubus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil dengan gambar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan tampilan tiga dimensi dasar dengan pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh kubus, kekeliruan khas pembaca adalah tertukar antara contoh kubus dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa hasil dengan gambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil dengan gambar secara tepat dalam rangkaian tampilan tiga dimensi dasar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil dengan gambar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dengan gambar dalam tampilan tiga dimensi dasar</li>
    <li>Kerangka: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1; dimensi hitung terkait: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil dengan gambar, dibaca persis dalam pakem cabang Geometri: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1. Istilah penyusunnya — memeriksa hasil dengan gambar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tampilan tiga dimensi dasar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil dengan gambar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil dengan gambar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tampilan tiga dimensi dasar yang memuat memeriksa hasil dengan gambar: diketahui dan ditanyakan ditulis lebih dulu, pakem konstruksi berjangka-penggaris serta GPS trilaterasi diterapkan pada memeriksa hasil dengan gambar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil dengan gambar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil dengan gambar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tampilan tiga dimensi dasar. Ruang subbab sebelumnya ("Contoh kubus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kubus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil dengan gambar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal tampilan tiga dimensi dasar untuk dipakai pada bab berikutnya, "Kurva Bezier sederhana". Pada peta cabang Geometri, pokok ini bertumpu pada pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil dengan gambar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kurva Bezier sederhana</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui titik kendali; Rumus interpolasi; Contoh kurva dua titik kendali; Memeriksa bentuk. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kurva Bezier sederhana sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Titik kendali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan titik kendali secara tepat dalam rangkaian kurva Bezier sederhana. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai titik kendali — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok titik kendali dalam kurva Bezier sederhana</li>
    <li>Kerangka: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik; dimensi hitung terkait: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti titik kendali sebagaimana dirumuskan pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Pembaca dikenalkan pada kosakata pokoknya — titik kendali — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kurva Bezier sederhana, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur titik kendali diringkas oleh pakem cabang berikut: fraktal Sierpinski dan Koch serta isometri determinan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi titik kendali pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus titik kendali dari awal sampai akhir: rumusan soal, penerapan pakem konstruksi berjangka-penggaris serta GPS trilaterasi pada titik kendali, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data titik kendali yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang titik kendali dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kurva Bezier sederhana dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Rumus interpolasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, titik kendali meletakkan bekal bagi seluruh rangkaian kurva Bezier sederhana. Ke depan, hasilnya diteruskan ke "Rumus interpolasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil titik kendali sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Rumus interpolasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rumus interpolasi secara tepat dalam rangkaian kurva Bezier sederhana. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok rumus interpolasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok rumus interpolasi dalam kurva Bezier sederhana</li>
    <li>Kerangka: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x); kerangka kerja terkait: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah rumus interpolasi, dibaca persis dalam pakem cabang Geometri: geometri bola Riemann dan sajian proyektif dua-titik-hilang. Istilah penyusunnya — rumus interpolasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kurva Bezier sederhana. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks rumus interpolasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada rumus interpolasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kurva Bezier sederhana yang memuat rumus interpolasi: diketahui dan ditanyakan ditulis lebih dulu, pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k diterapkan pada rumus interpolasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada rumus interpolasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada rumus interpolasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kurva Bezier sederhana. Ruang subbab sebelumnya ("Titik kendali") dan subbab berikutnya ("Contoh kurva dua titik kendali") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Titik kendali" sebagai bekal masuk; tanpa bekal itu, rumus interpolasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh kurva dua titik kendali", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada rumus interpolasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Contoh kurva dua titik kendali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kurva dua titik kendali secara tepat dalam rangkaian kurva Bezier sederhana. Pada akhir subbab, pembaca sanggup membedakan contoh kurva dua titik kendali dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kurva Bezier sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kurva dua titik kendali dalam kurva Bezier sederhana</li>
    <li>Kerangka: konstruksi berjangka-penggaris serta GPS trilaterasi; dimensi hitung terkait: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kurva dua titik kendali, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Unsur istilah yang menyusunnya (contoh kurva dua titik kendali) diurai lebih dulu, sebab kekeliruan pada kurva Bezier sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kurva dua titik kendali.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kurva dua titik kendali, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kurva Bezier sederhana yang memuat contoh kurva dua titik kendali: diketahui dan ditanyakan ditulis lebih dulu, pakem konstruksi berjangka-penggaris serta GPS trilaterasi diterapkan pada contoh kurva dua titik kendali baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kurva dua titik kendali diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kurva dua titik kendali, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kurva Bezier sederhana. Ruang subbab sebelumnya ("Rumus interpolasi") dan subbab berikutnya ("Memeriksa bentuk") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Rumus interpolasi" sebagai bekal masuk; tanpa bekal itu, contoh kurva dua titik kendali kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa bentuk", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh kurva dua titik kendali ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa bentuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa bentuk secara tepat dalam rangkaian kurva Bezier sederhana. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa bentuk dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa bentuk dalam kurva Bezier sederhana</li>
    <li>Kerangka: fraktal Sierpinski dan Koch serta isometri determinan; kerangka kerja terkait: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa bentuk dipahami mengikuti pakem cabang Geometri — postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang. Unsur istilah yang menyusunnya (memeriksa bentuk) diurai lebih dulu, sebab kekeliruan pada kurva Bezier sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa bentuk bertumpu pada pakem cabang ini: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa bentuk dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kurva Bezier sederhana diambil kasus yang memuat memeriksa bentuk, lalu memeriksa bentuk dikerjakan mengikuti pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa bentuk dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa bentuk harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kurva Bezier sederhana. Ruang subbab sebelumnya ("Contoh kurva dua titik kendali") dan subbab berikutnya ("Menaksir waktu proses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kurva dua titik kendali" sebagai bekal masuk; tanpa bekal itu, memeriksa bentuk kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menaksir waktu proses", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan kurva Bezier sederhana dengan pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa bentuk, kekeliruan khas pembaca adalah tertukar antara memeriksa bentuk dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir waktu proses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menaksir waktu proses secara tepat dalam rangkaian kurva Bezier sederhana. Pada akhir subbab, pembaca sanggup membedakan menaksir waktu proses dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kurva Bezier sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menaksir waktu proses dalam kurva Bezier sederhana</li>
    <li>Kerangka: geometri bola Riemann dan sajian proyektif dua-titik-hilang; dimensi hitung terkait: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menaksir waktu proses sebagaimana dirumuskan pakem cabang Geometri: geometri bola Riemann dan sajian proyektif dua-titik-hilang. Pembaca dikenalkan pada kosakata pokoknya — menaksir waktu proses — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kurva Bezier sederhana, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menaksir waktu proses diringkas oleh pakem cabang berikut: tripel Pythagoras pada segitiga siku-siku. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menaksir waktu proses pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menaksir waktu proses dari awal sampai akhir: rumusan soal, penerapan pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur pada menaksir waktu proses, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menaksir waktu proses yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menaksir waktu proses dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kurva Bezier sederhana. Ruang subbab sebelumnya ("Memeriksa bentuk") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa bentuk" sebagai bekal masuk; tanpa bekal itu, menaksir waktu proses kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kurva Bezier sederhana untuk dipakai pada bab berikutnya, "Pengujian tabrakan benda". Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem konstruksi berjangka-penggaris serta GPS trilaterasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menaksir waktu proses sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menaksir waktu proses rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kurva Bezier sederhana. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tripel Pythagoras pada segitiga siku-siku, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pengujian tabrakan benda</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui kotak pembatas; Uji tumpang tindih; Contoh dua kotak; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pengujian tabrakan benda sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kotak pembatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kotak pembatas secara tepat dalam rangkaian pengujian tabrakan benda. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kotak pembatas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kotak pembatas dalam pengujian tabrakan benda</li>
    <li>Kerangka: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang; dimensi hitung terkait: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kotak pembatas dipahami mengikuti pakem cabang Geometri — tripel Pythagoras pada segitiga siku-siku. Istilah penyusunnya — kotak pembatas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pengujian tabrakan benda. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kotak pembatas bertumpu pada pakem cabang ini: fraktal Sierpinski dan Koch serta isometri determinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kotak pembatas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pengujian tabrakan benda diambil kasus yang memuat kotak pembatas, lalu kotak pembatas dikerjakan mengikuti pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kotak pembatas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kotak pembatas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pengujian tabrakan benda. Ruang subbab berikutnya ("Uji tumpang tindih") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kotak pembatas meletakkan bekal bagi seluruh rangkaian pengujian tabrakan benda. Ke depan, hasilnya diteruskan ke "Uji tumpang tindih", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan pengujian tabrakan benda dengan pakem translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Uji tumpang tindih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji tumpang tindih secara tepat dalam rangkaian pengujian tabrakan benda. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok uji tumpang tindih tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok uji tumpang tindih dalam pengujian tabrakan benda</li>
    <li>Kerangka: syarat berpenyiku 90 derajat dan berpelurus 180 derajat; kerangka kerja terkait: konstruksi berjangka-penggaris serta GPS trilaterasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti uji tumpang tindih sebagaimana dirumuskan pakem cabang Geometri: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1. Unsur istilah yang menyusunnya (uji tumpang tindih) diurai lebih dulu, sebab kekeliruan pada pengujian tabrakan benda umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur uji tumpang tindih diringkas oleh pakem cabang berikut: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi uji tumpang tindih pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus uji tumpang tindih dari awal sampai akhir: rumusan soal, penerapan pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang pada uji tumpang tindih, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data uji tumpang tindih yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang uji tumpang tindih dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pengujian tabrakan benda. Ruang subbab sebelumnya ("Kotak pembatas") dan subbab berikutnya ("Contoh dua kotak") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kotak pembatas" sebagai bekal masuk; tanpa bekal itu, uji tumpang tindih kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh dua kotak", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil uji tumpang tindih sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada uji tumpang tindih rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pengujian tabrakan benda. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Contoh dua kotak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh dua kotak secara tepat dalam rangkaian pengujian tabrakan benda. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh dua kotak tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh dua kotak dalam pengujian tabrakan benda</li>
    <li>Kerangka: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; dimensi hitung terkait: konstruksi berjangka-penggaris serta GPS trilaterasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh dua kotak sebagaimana dirumuskan pakem cabang Geometri: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Istilah penyusunnya — contoh dua kotak — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pengujian tabrakan benda. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh dua kotak diringkas oleh pakem cabang berikut: fraktal Sierpinski dan Koch serta isometri determinan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh dua kotak pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh dua kotak dari awal sampai akhir: rumusan soal, penerapan pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang pada contoh dua kotak, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh dua kotak yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh dua kotak dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pengujian tabrakan benda. Ruang subbab sebelumnya ("Uji tumpang tindih") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Uji tumpang tindih" sebagai bekal masuk; tanpa bekal itu, contoh dua kotak kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh dua kotak sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian pengujian tabrakan benda. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam pengujian tabrakan benda</li>
    <li>Kerangka: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur; kerangka kerja terkait: konstruksi berjangka-penggaris serta GPS trilaterasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Geometri: tripel Pythagoras pada segitiga siku-siku. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pengujian tabrakan benda. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem konstruksi berjangka-penggaris serta GPS trilaterasi pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pengujian tabrakan benda. Ruang subbab sebelumnya ("Contoh dua kotak") dan subbab berikutnya ("Latihan menuliskan langkah algoritme") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh dua kotak" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menuliskan langkah algoritme", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pengujian tabrakan benda. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menuliskan langkah algoritme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menuliskan langkah algoritme secara tepat dalam rangkaian pengujian tabrakan benda. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menuliskan langkah algoritme tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menuliskan langkah algoritme dalam pengujian tabrakan benda</li>
    <li>Kerangka: tripel Pythagoras pada segitiga siku-siku; dimensi hitung terkait: fraktal Sierpinski dan Koch serta isometri determinan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menuliskan langkah algoritme sebagaimana dirumuskan pakem cabang Geometri: geometri bola Riemann dan sajian proyektif dua-titik-hilang. Pembaca dikenalkan pada kosakata pokoknya — latihan menuliskan langkah algoritme — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pengujian tabrakan benda, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menuliskan langkah algoritme diringkas oleh pakem cabang berikut: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menuliskan langkah algoritme pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menuliskan langkah algoritme dari awal sampai akhir: rumusan soal, penerapan pakem tripel Pythagoras pada segitiga siku-siku pada latihan menuliskan langkah algoritme, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menuliskan langkah algoritme yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menuliskan langkah algoritme dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pengujian tabrakan benda. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, latihan menuliskan langkah algoritme kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pengujian tabrakan benda untuk dipakai pada bab berikutnya, "Kajian kasus tata letak peta digital". Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem fraktal Sierpinski dan Koch serta isometri determinan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menuliskan langkah algoritme sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menuliskan langkah algoritme rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pengujian tabrakan benda. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kajian kasus tata letak peta digital</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui menentukan posisi objek; Menghindari tumpang tindih label; Contoh peta kota; Menilai hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kajian kasus tata letak peta digital sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Menentukan posisi objek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menentukan posisi objek secara tepat dalam rangkaian kajian kasus tata letak peta digital. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menentukan posisi objek dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menentukan posisi objek dalam kajian kasus tata letak peta digital</li>
    <li>Kerangka: gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1; dimensi hitung terkait: fraktal Sierpinski dan Koch serta isometri determinan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menentukan posisi objek sebagaimana dirumuskan pakem cabang Geometri: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Unsur istilah yang menyusunnya (menentukan posisi objek) diurai lebih dulu, sebab kekeliruan pada kajian kasus tata letak peta digital umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menentukan posisi objek diringkas oleh pakem cabang berikut: geometri bola Riemann dan sajian proyektif dua-titik-hilang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menentukan posisi objek pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menentukan posisi objek dari awal sampai akhir: rumusan soal, penerapan pakem translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x) pada menentukan posisi objek, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menentukan posisi objek yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menentukan posisi objek dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus tata letak peta digital dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Menghindari tumpang tindih label") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, menentukan posisi objek meletakkan bekal bagi seluruh rangkaian kajian kasus tata letak peta digital. Ke depan, hasilnya diteruskan ke "Menghindari tumpang tindih label", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menentukan posisi objek sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menentukan posisi objek rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kajian kasus tata letak peta digital. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem geometri bola Riemann dan sajian proyektif dua-titik-hilang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Menghindari tumpang tindih label</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghindari tumpang tindih label secara tepat dalam rangkaian kajian kasus tata letak peta digital. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menghindari tumpang tindih label dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghindari tumpang tindih label dalam kajian kasus tata letak peta digital</li>
    <li>Kerangka: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik; kerangka kerja terkait: fraktal Sierpinski dan Koch serta isometri determinan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menghindari tumpang tindih label sebagaimana dirumuskan pakem cabang Geometri: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k. Istilah penyusunnya — menghindari tumpang tindih label — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus tata letak peta digital. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menghindari tumpang tindih label diringkas oleh pakem cabang berikut: geometri bola Riemann dan sajian proyektif dua-titik-hilang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menghindari tumpang tindih label pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menghindari tumpang tindih label dari awal sampai akhir: rumusan soal, penerapan pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang pada menghindari tumpang tindih label, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menghindari tumpang tindih label yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menghindari tumpang tindih label dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus tata letak peta digital. Ruang subbab sebelumnya ("Menentukan posisi objek") dan subbab berikutnya ("Contoh peta kota") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menentukan posisi objek" sebagai bekal masuk; tanpa bekal itu, menghindari tumpang tindih label kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh peta kota", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Geometri ditopang oleh pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menghindari tumpang tindih label sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Contoh peta kota</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh peta kota secara tepat dalam rangkaian kajian kasus tata letak peta digital. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh peta kota dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh peta kota dalam kajian kasus tata letak peta digital</li>
    <li>Kerangka: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x); dimensi hitung terkait: geometri bola Riemann dan sajian proyektif dua-titik-hilang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh peta kota dipahami mengikuti pakem cabang Geometri — gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1. Pembaca dikenalkan pada kosakata pokoknya — contoh peta kota — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus tata letak peta digital, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh peta kota bertumpu pada pakem cabang ini: syarat berpenyiku 90 derajat dan berpelurus 180 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh peta kota dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus tata letak peta digital diambil kasus yang memuat contoh peta kota, lalu contoh peta kota dikerjakan mengikuti pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh peta kota dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh peta kota harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus tata letak peta digital dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menghindari tumpang tindih label") dan subbab berikutnya ("Menilai hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menghindari tumpang tindih label" sebagai bekal masuk; tanpa bekal itu, contoh peta kota kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menilai hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan kajian kasus tata letak peta digital dengan pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh peta kota, kekeliruan khas pembaca adalah tertukar antara contoh peta kota dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Menilai hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menilai hasil secara tepat dalam rangkaian kajian kasus tata letak peta digital. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menilai hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menilai hasil dalam kajian kasus tata letak peta digital</li>
    <li>Kerangka: konstruksi berjangka-penggaris serta GPS trilaterasi; kerangka kerja terkait: geometri bola Riemann dan sajian proyektif dua-titik-hilang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menilai hasil dipahami mengikuti pakem cabang Geometri — tripel Pythagoras pada segitiga siku-siku. Pembaca dikenalkan pada kosakata pokoknya — menilai hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus tata letak peta digital, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menilai hasil bertumpu pada pakem cabang ini: fraktal Sierpinski dan Koch serta isometri determinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menilai hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus tata letak peta digital diambil kasus yang memuat menilai hasil, lalu menilai hasil dikerjakan mengikuti pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menilai hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menilai hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus tata letak peta digital. Ruang subbab sebelumnya ("Contoh peta kota") dan subbab berikutnya ("Memeriksa hasil dengan gambar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh peta kota" sebagai bekal masuk; tanpa bekal itu, menilai hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil dengan gambar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan kajian kasus tata letak peta digital dengan pakem postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa hasil dengan gambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil dengan gambar secara tepat dalam rangkaian kajian kasus tata letak peta digital. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil dengan gambar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dengan gambar dalam kajian kasus tata letak peta digital</li>
    <li>Kerangka: fraktal Sierpinski dan Koch serta isometri determinan; dimensi hitung terkait: geometri bola Riemann dan sajian proyektif dua-titik-hilang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil dengan gambar, dibaca persis dalam pakem cabang Geometri: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x). Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil dengan gambar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus tata letak peta digital, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: geometri bola Riemann dan sajian proyektif dua-titik-hilang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil dengan gambar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil dengan gambar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus tata letak peta digital yang memuat memeriksa hasil dengan gambar: diketahui dan ditanyakan ditulis lebih dulu, pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1 diterapkan pada memeriksa hasil dengan gambar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil dengan gambar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil dengan gambar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus tata letak peta digital. Ruang subbab sebelumnya ("Menilai hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menilai hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil dengan gambar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kajian kasus tata letak peta digital untuk dipakai pada bab berikutnya, "Proyek mini program gambar pola". Pada peta cabang Geometri, pokok ini bertumpu pada pakem unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Proyek mini program gambar pola</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Geometri Komputasi" (Bidang Matematika, cabang Geometri, kelompok 06. Geometri Modern). Isi bab bergerak melalui memilih pola sederhana; Menyusun langkah program; Menggambar pola; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan proyek mini program gambar pola sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Memilih pola sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memilih pola sederhana secara tepat dalam rangkaian proyek mini program gambar pola. Pada akhir subbab, pembaca sanggup membedakan memilih pola sederhana dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam proyek mini program gambar pola.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memilih pola sederhana dalam proyek mini program gambar pola</li>
    <li>Kerangka: geometri bola Riemann dan sajian proyektif dua-titik-hilang; dimensi hitung terkait: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memilih pola sederhana dipahami mengikuti pakem cabang Geometri — translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x). Pembaca dikenalkan pada kosakata pokoknya — memilih pola sederhana — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di proyek mini program gambar pola, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memilih pola sederhana bertumpu pada pakem cabang ini: geometri bola Riemann dan sajian proyektif dua-titik-hilang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memilih pola sederhana dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi proyek mini program gambar pola diambil kasus yang memuat memilih pola sederhana, lalu memilih pola sederhana dikerjakan mengikuti pakem konstruksi berjangka-penggaris serta GPS trilaterasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memilih pola sederhana dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memilih pola sederhana harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam proyek mini program gambar pola. Ruang subbab berikutnya ("Menyusun langkah program") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, memilih pola sederhana meletakkan bekal bagi seluruh rangkaian proyek mini program gambar pola. Ke depan, hasilnya diteruskan ke "Menyusun langkah program", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan proyek mini program gambar pola dengan pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun langkah program</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun langkah program secara tepat dalam rangkaian proyek mini program gambar pola. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyusun langkah program tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun langkah program dalam proyek mini program gambar pola</li>
    <li>Kerangka: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang; kerangka kerja terkait: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyusun langkah program dipahami mengikuti pakem cabang Geometri — konstruksi berjangka-penggaris serta GPS trilaterasi. Unsur istilah yang menyusunnya (menyusun langkah program) diurai lebih dulu, sebab kekeliruan pada proyek mini program gambar pola umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyusun langkah program bertumpu pada pakem cabang ini: fraktal Sierpinski dan Koch serta isometri determinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyusun langkah program dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi proyek mini program gambar pola diambil kasus yang memuat menyusun langkah program, lalu menyusun langkah program dikerjakan mengikuti pakem translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyusun langkah program dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyusun langkah program harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam proyek mini program gambar pola. Ruang subbab sebelumnya ("Memilih pola sederhana") dan subbab berikutnya ("Menggambar pola") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memilih pola sederhana" sebagai bekal masuk; tanpa bekal itu, menyusun langkah program kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menggambar pola", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Geometri, subbab ini menempati simpul yang menghubungkan proyek mini program gambar pola dengan pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyusun langkah program, kekeliruan khas pembaca adalah tertukar antara menyusun langkah program dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menggambar pola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menggambar pola secara tepat dalam rangkaian proyek mini program gambar pola. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menggambar pola dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menggambar pola dalam proyek mini program gambar pola</li>
    <li>Kerangka: syarat berpenyiku 90 derajat dan berpelurus 180 derajat; dimensi hitung terkait: postulat Euclid dan unsur tak-terdefinisi titik-garis-bidang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menggambar pola, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Pembaca dikenalkan pada kosakata pokoknya — menggambar pola — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di proyek mini program gambar pola, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: fraktal Sierpinski dan Koch serta isometri determinan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menggambar pola.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menggambar pola, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang proyek mini program gambar pola yang memuat menggambar pola: diketahui dan ditanyakan ditulis lebih dulu, pakem tripel Pythagoras pada segitiga siku-siku diterapkan pada menggambar pola baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menggambar pola diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menggambar pola, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini proyek mini program gambar pola dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyusun langkah program") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun langkah program" sebagai bekal masuk; tanpa bekal itu, menggambar pola kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menggambar pola ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fraktal Sierpinski dan Koch serta isometri determinan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian proyek mini program gambar pola. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam proyek mini program gambar pola</li>
    <li>Kerangka: kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k; kerangka kerja terkait: syarat berpenyiku 90 derajat dan berpelurus 180 derajat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Geometri: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x). Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada proyek mini program gambar pola umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang proyek mini program gambar pola yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini proyek mini program gambar pola dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menggambar pola") dan subbab berikutnya ("Menaksir waktu proses") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menggambar pola" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menaksir waktu proses", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Geometri, pokok ini bertumpu pada pakem gradien m: sejajar m1 = m2, tegak lurus m1*m2 = -1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir waktu proses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menaksir waktu proses secara tepat dalam rangkaian proyek mini program gambar pola. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menaksir waktu proses dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menaksir waktu proses dalam proyek mini program gambar pola</li>
    <li>Kerangka: unsur lingkaran: jari-jari, diameter d = 2r, busur, dan tali busur; dimensi hitung terkait: syarat berpenyiku 90 derajat dan berpelurus 180 derajat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menaksir waktu proses, dibaca persis dalam pakem cabang Geometri: lingkaran (x-a)^2 + (y-b)^2 = r^2 dan jarak dua titik. Istilah penyusunnya — menaksir waktu proses — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam proyek mini program gambar pola. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menaksir waktu proses.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menaksir waktu proses, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang proyek mini program gambar pola yang memuat menaksir waktu proses: diketahui dan ditanyakan ditulis lebih dulu, pakem kongruensi SSS/SAS/ASA serta kesebangunan AA dan skala k diterapkan pada menaksir waktu proses baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menaksir waktu proses diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menaksir waktu proses, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam proyek mini program gambar pola. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menaksir waktu proses kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok 06. Geometri Modern. Pada peta cabang Geometri, pokok ini bertumpu pada pakem syarat berpenyiku 90 derajat dan berpelurus 180 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menaksir waktu proses ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (translasi (x+a, y+b) dan rotasi 90 derajat (x,y) ke (-y,x)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>
