<h1>Opsi: Konsep, Payoff, dan Paritas Put-Call</h1>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> opsi — call serta put, sifat dasar, diagram payoff, dan paritas put-call; strategi opsi beserta lindung nilai menjadi milik Buku 28, model binomial menjadi milik Buku 29, rumus Black-Scholes serta Greeks menjadi milik Buku 30, perhitungan probabilitas serta nilai harap aset acuan menjadi milik cabang Probabilitas.</p>

<details>
<summary><h2>Bab 1: Gagasan opsi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui hak bukan kewajiban; Opsi beli dan opsi jual; Contoh kasus; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gagasan opsi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Hak bukan kewajiban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hak bukan kewajiban secara tepat dalam rangkaian gagasan opsi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai hak bukan kewajiban — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok hak bukan kewajiban dalam gagasan opsi</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dimensi hitung terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah hak bukan kewajiban, dibaca persis dalam pakem cabang Matematika Keuangan: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Unsur istilah yang menyusunnya (hak bukan kewajiban) diurai lebih dulu, sebab kekeliruan pada gagasan opsi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan Fisher: nominal = riil + inflasi secara gabungan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks hak bukan kewajiban.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada hak bukan kewajiban, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan opsi yang memuat hak bukan kewajiban: diketahui dan ditanyakan ditulis lebih dulu, pakem durasi Macaulay dan convexity, imunisasi Redington diterapkan pada hak bukan kewajiban baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada hak bukan kewajiban diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada hak bukan kewajiban, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan opsi. Ruang subbab berikutnya ("Opsi beli dan opsi jual") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, hak bukan kewajiban meletakkan bekal bagi seluruh rangkaian gagasan opsi. Ke depan, hasilnya diteruskan ke "Opsi beli dan opsi jual", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada hak bukan kewajiban ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan Fisher: nominal = riil + inflasi secara gabungan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Opsi beli dan opsi jual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan opsi beli dan opsi jual secara tepat dalam rangkaian gagasan opsi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai opsi beli — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok opsi beli dalam gagasan opsi</li>
    <li>Pokok opsi jual pada subbab ini</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; kerangka kerja terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: opsi beli dan opsi jual dipahami mengikuti pakem cabang Matematika Keuangan — suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Istilah penyusunnya — opsi beli; opsi jual — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan opsi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada opsi beli dan opsi jual bertumpu pada pakem cabang ini: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal opsi beli dan opsi jual dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan opsi diambil kasus yang memuat opsi beli, lalu opsi beli dan opsi jual dikerjakan mengikuti pakem durasi Macaulay dan convexity, imunisasi Redington sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data opsi beli dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga opsi beli dan opsi jual harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan opsi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Hak bukan kewajiban") dan subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hak bukan kewajiban" sebagai bekal masuk; tanpa bekal itu, opsi beli dan opsi jual kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan gagasan opsi dengan pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian gagasan opsi. Pada akhir subbab, pembaca sanggup membedakan contoh kasus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan opsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam gagasan opsi</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; dimensi hitung terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Matematika Keuangan: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gagasan opsi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan opsi. Ruang subbab sebelumnya ("Opsi beli dan opsi jual") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Opsi beli dan opsi jual" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem durasi Macaulay dan convexity, imunisasi Redington; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh kasus rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gagasan opsi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian gagasan opsi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam gagasan opsi</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; kerangka kerja terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Matematika Keuangan — cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan opsi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: durasi Macaulay dan convexity, imunisasi Redington. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan opsi diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem persamaan Fisher: nominal = riil + inflasi secara gabungan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan opsi. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Latihan menghitung imbal hasil opsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung imbal hasil opsi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan gagasan opsi dengan pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung imbal hasil opsi secara tepat dalam rangkaian gagasan opsi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menghitung imbal hasil opsi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung imbal hasil opsi dalam gagasan opsi</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; dimensi hitung terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menghitung imbal hasil opsi dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (latihan menghitung imbal hasil opsi) diurai lebih dulu, sebab kekeliruan pada gagasan opsi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menghitung imbal hasil opsi bertumpu pada pakem cabang ini: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menghitung imbal hasil opsi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan opsi diambil kasus yang memuat latihan menghitung imbal hasil opsi, lalu latihan menghitung imbal hasil opsi dikerjakan mengikuti pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menghitung imbal hasil opsi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menghitung imbal hasil opsi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan opsi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Memeriksa harga pelaksanaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, latihan menghitung imbal hasil opsi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa harga pelaksanaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan gagasan opsi dengan pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menghitung imbal hasil opsi, kekeliruan khas pembaca adalah tertukar antara latihan menghitung imbal hasil opsi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa harga pelaksanaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa harga pelaksanaan secara tepat dalam rangkaian gagasan opsi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa harga pelaksanaan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa harga pelaksanaan dalam gagasan opsi</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; kerangka kerja terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa harga pelaksanaan, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — memeriksa harga pelaksanaan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gagasan opsi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa harga pelaksanaan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa harga pelaksanaan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan opsi yang memuat memeriksa harga pelaksanaan: diketahui dan ditanyakan ditulis lebih dulu, pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi diterapkan pada memeriksa harga pelaksanaan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa harga pelaksanaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa harga pelaksanaan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan opsi. Ruang subbab sebelumnya ("Latihan menghitung imbal hasil opsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menghitung imbal hasil opsi" sebagai bekal masuk; tanpa bekal itu, memeriksa harga pelaksanaan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gagasan opsi untuk dipakai pada bab berikutnya, "Imbal hasil opsi beli saat jatuh tempo". Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Imbal hasil opsi beli saat jatuh tempo</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan imbal hasil opsi beli saat jatuh tempo sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian imbal hasil opsi beli saat jatuh tempo. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kasus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam imbal hasil opsi beli saat jatuh tempo</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dimensi hitung terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Matematika Keuangan — Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di imbal hasil opsi beli saat jatuh tempo, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: amortisasi efektif bunga menurun lawan sliding pokok tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi imbal hasil opsi beli saat jatuh tempo diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam imbal hasil opsi beli saat jatuh tempo. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian imbal hasil opsi beli saat jatuh tempo. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan imbal hasil opsi beli saat jatuh tempo dengan pakem durasi Macaulay dan convexity, imunisasi Redington; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian imbal hasil opsi beli saat jatuh tempo. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam imbal hasil opsi beli saat jatuh tempo</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; kerangka kerja terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Matematika Keuangan: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di imbal hasil opsi beli saat jatuh tempo, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: persamaan Fisher: nominal = riil + inflasi secara gabungan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini imbal hasil opsi beli saat jatuh tempo dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam imbal hasil opsi beli saat jatuh tempo. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian imbal hasil opsi beli saat jatuh tempo. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam imbal hasil opsi beli saat jatuh tempo</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; dimensi hitung terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam imbal hasil opsi beli saat jatuh tempo. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang imbal hasil opsi beli saat jatuh tempo yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem amortisasi efektif bunga menurun lawan sliding pokok tetap diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam imbal hasil opsi beli saat jatuh tempo. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian imbal hasil opsi beli saat jatuh tempo. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam imbal hasil opsi beli saat jatuh tempo</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); kerangka kerja terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Matematika Keuangan — Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam imbal hasil opsi beli saat jatuh tempo. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi imbal hasil opsi beli saat jatuh tempo diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem persamaan Fisher: nominal = riil + inflasi secara gabungan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam imbal hasil opsi beli saat jatuh tempo. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa harga pelaksanaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa harga pelaksanaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan imbal hasil opsi beli saat jatuh tempo dengan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat hasil, kekeliruan khas pembaca adalah tertukar antara mencatat hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa harga pelaksanaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa harga pelaksanaan secara tepat dalam rangkaian imbal hasil opsi beli saat jatuh tempo. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa harga pelaksanaan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa harga pelaksanaan dalam imbal hasil opsi beli saat jatuh tempo</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; dimensi hitung terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa harga pelaksanaan, dibaca persis dalam pakem cabang Matematika Keuangan: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Istilah penyusunnya — memeriksa harga pelaksanaan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam imbal hasil opsi beli saat jatuh tempo. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa harga pelaksanaan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa harga pelaksanaan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang imbal hasil opsi beli saat jatuh tempo yang memuat memeriksa harga pelaksanaan: diketahui dan ditanyakan ditulis lebih dulu, pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) diterapkan pada memeriksa harga pelaksanaan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa harga pelaksanaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa harga pelaksanaan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini imbal hasil opsi beli saat jatuh tempo dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa harga pelaksanaan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal imbal hasil opsi beli saat jatuh tempo untuk dipakai pada bab berikutnya, "Imbal hasil opsi jual saat jatuh tempo". Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa harga pelaksanaan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Imbal hasil opsi jual saat jatuh tempo</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan imbal hasil opsi jual saat jatuh tempo sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian imbal hasil opsi jual saat jatuh tempo. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kasus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam imbal hasil opsi jual saat jatuh tempo</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dimensi hitung terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Matematika Keuangan: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di imbal hasil opsi jual saat jatuh tempo, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang imbal hasil opsi jual saat jatuh tempo yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam imbal hasil opsi jual saat jatuh tempo. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian imbal hasil opsi jual saat jatuh tempo. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem durasi Macaulay dan convexity, imunisasi Redington dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh kasus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian imbal hasil opsi jual saat jatuh tempo. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam imbal hasil opsi jual saat jatuh tempo</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; kerangka kerja terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Matematika Keuangan — nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam imbal hasil opsi jual saat jatuh tempo. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi imbal hasil opsi jual saat jatuh tempo diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam imbal hasil opsi jual saat jatuh tempo. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan imbal hasil opsi jual saat jatuh tempo dengan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian imbal hasil opsi jual saat jatuh tempo. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam imbal hasil opsi jual saat jatuh tempo</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; dimensi hitung terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Matematika Keuangan — amortisasi efektif bunga menurun lawan sliding pokok tetap. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam imbal hasil opsi jual saat jatuh tempo. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi imbal hasil opsi jual saat jatuh tempo diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam imbal hasil opsi jual saat jatuh tempo. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan imbal hasil opsi jual saat jatuh tempo dengan pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian imbal hasil opsi jual saat jatuh tempo. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam imbal hasil opsi jual saat jatuh tempo</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; kerangka kerja terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Matematika Keuangan: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam imbal hasil opsi jual saat jatuh tempo. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang imbal hasil opsi jual saat jatuh tempo yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem persamaan Fisher: nominal = riil + inflasi secara gabungan diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini imbal hasil opsi jual saat jatuh tempo dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menghitung imbal hasil opsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung imbal hasil opsi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung imbal hasil opsi secara tepat dalam rangkaian imbal hasil opsi jual saat jatuh tempo. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menghitung imbal hasil opsi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung imbal hasil opsi dalam imbal hasil opsi jual saat jatuh tempo</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; dimensi hitung terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menghitung imbal hasil opsi, dibaca persis dalam pakem cabang Matematika Keuangan: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Pembaca dikenalkan pada kosakata pokoknya — latihan menghitung imbal hasil opsi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di imbal hasil opsi jual saat jatuh tempo, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menghitung imbal hasil opsi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menghitung imbal hasil opsi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang imbal hasil opsi jual saat jatuh tempo yang memuat latihan menghitung imbal hasil opsi: diketahui dan ditanyakan ditulis lebih dulu, pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap diterapkan pada latihan menghitung imbal hasil opsi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menghitung imbal hasil opsi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menghitung imbal hasil opsi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam imbal hasil opsi jual saat jatuh tempo. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menghitung imbal hasil opsi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal imbal hasil opsi jual saat jatuh tempo untuk dipakai pada bab berikutnya, "Premi opsi dan nilai intrinsik". Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menghitung imbal hasil opsi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Premi opsi dan nilai intrinsik</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan premi opsi dan nilai intrinsik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian premi opsi dan nilai intrinsik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kasus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam premi opsi dan nilai intrinsik</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; dimensi hitung terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Matematika Keuangan — nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada premi opsi dan nilai intrinsik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi premi opsi dan nilai intrinsik diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam premi opsi dan nilai intrinsik. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian premi opsi dan nilai intrinsik. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan premi opsi dan nilai intrinsik dengan pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh kasus, kekeliruan khas pembaca adalah tertukar antara contoh kasus dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian premi opsi dan nilai intrinsik. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam premi opsi dan nilai intrinsik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam premi opsi dan nilai intrinsik</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; kerangka kerja terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Matematika Keuangan — nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam premi opsi dan nilai intrinsik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi premi opsi dan nilai intrinsik diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam premi opsi dan nilai intrinsik. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan premi opsi dan nilai intrinsik dengan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa hasil, kekeliruan khas pembaca adalah tertukar antara memeriksa hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian premi opsi dan nilai intrinsik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam premi opsi dan nilai intrinsik</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; dimensi hitung terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Matematika Keuangan: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam premi opsi dan nilai intrinsik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang premi opsi dan nilai intrinsik yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam premi opsi dan nilai intrinsik. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian premi opsi dan nilai intrinsik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam premi opsi dan nilai intrinsik</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; kerangka kerja terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam premi opsi dan nilai intrinsik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam premi opsi dan nilai intrinsik. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menghitung imbal hasil opsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung imbal hasil opsi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam premi opsi dan nilai intrinsik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung imbal hasil opsi secara tepat dalam rangkaian premi opsi dan nilai intrinsik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menghitung imbal hasil opsi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung imbal hasil opsi dalam premi opsi dan nilai intrinsik</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dimensi hitung terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menghitung imbal hasil opsi sebagaimana dirumuskan pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Unsur istilah yang menyusunnya (latihan menghitung imbal hasil opsi) diurai lebih dulu, sebab kekeliruan pada premi opsi dan nilai intrinsik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menghitung imbal hasil opsi diringkas oleh pakem cabang berikut: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menghitung imbal hasil opsi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menghitung imbal hasil opsi dari awal sampai akhir: rumusan soal, penerapan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i pada latihan menghitung imbal hasil opsi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menghitung imbal hasil opsi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menghitung imbal hasil opsi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam premi opsi dan nilai intrinsik. Ruang subbab sebelumnya ("Mencatat hasil") dan subbab berikutnya ("Memeriksa harga pelaksanaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menghitung imbal hasil opsi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa harga pelaksanaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem persamaan Fisher: nominal = riil + inflasi secara gabungan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menghitung imbal hasil opsi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menghitung imbal hasil opsi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam premi opsi dan nilai intrinsik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa harga pelaksanaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa harga pelaksanaan secara tepat dalam rangkaian premi opsi dan nilai intrinsik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa harga pelaksanaan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa harga pelaksanaan dalam premi opsi dan nilai intrinsik</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; kerangka kerja terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa harga pelaksanaan sebagaimana dirumuskan pakem cabang Matematika Keuangan: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Istilah penyusunnya — memeriksa harga pelaksanaan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam premi opsi dan nilai intrinsik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa harga pelaksanaan diringkas oleh pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa harga pelaksanaan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa harga pelaksanaan dari awal sampai akhir: rumusan soal, penerapan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i pada memeriksa harga pelaksanaan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa harga pelaksanaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa harga pelaksanaan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam premi opsi dan nilai intrinsik. Ruang subbab sebelumnya ("Latihan menghitung imbal hasil opsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menghitung imbal hasil opsi" sebagai bekal masuk; tanpa bekal itu, memeriksa harga pelaksanaan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal premi opsi dan nilai intrinsik untuk dipakai pada bab berikutnya, "Opsi di dalam dan di luar nilai". Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa harga pelaksanaan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa harga pelaksanaan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam premi opsi dan nilai intrinsik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Opsi di dalam dan di luar nilai</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui contoh pembanding; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan opsi di dalam dan di luar nilai sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pembanding secara tepat dalam rangkaian opsi di dalam dan di luar nilai. Pada akhir subbab, pembaca sanggup membedakan contoh pembanding dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam opsi di dalam dan di luar nilai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pembanding dalam opsi di dalam dan di luar nilai</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dimensi hitung terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh pembanding sebagaimana dirumuskan pakem cabang Matematika Keuangan: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Unsur istilah yang menyusunnya (contoh pembanding) diurai lebih dulu, sebab kekeliruan pada opsi di dalam dan di luar nilai umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh pembanding diringkas oleh pakem cabang berikut: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh pembanding pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh pembanding dari awal sampai akhir: rumusan soal, penerapan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan pada contoh pembanding, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh pembanding yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh pembanding dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini opsi di dalam dan di luar nilai dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh pembanding meletakkan bekal bagi seluruh rangkaian opsi di dalam dan di luar nilai. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh pembanding sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh pembanding rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam opsi di dalam dan di luar nilai. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian opsi di dalam dan di luar nilai. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam opsi di dalam dan di luar nilai</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; kerangka kerja terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Matematika Keuangan — nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam opsi di dalam dan di luar nilai. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi opsi di dalam dan di luar nilai diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam opsi di dalam dan di luar nilai. Ruang subbab sebelumnya ("Contoh pembanding") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pembanding" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan opsi di dalam dan di luar nilai dengan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa hasil, kekeliruan khas pembaca adalah tertukar antara memeriksa hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian opsi di dalam dan di luar nilai. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam opsi di dalam dan di luar nilai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam opsi di dalam dan di luar nilai</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; dimensi hitung terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Matematika Keuangan: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam opsi di dalam dan di luar nilai. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang opsi di dalam dan di luar nilai yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem amortisasi efektif bunga menurun lawan sliding pokok tetap diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam opsi di dalam dan di luar nilai. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian opsi di dalam dan di luar nilai. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam opsi di dalam dan di luar nilai</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; kerangka kerja terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Matematika Keuangan — nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam opsi di dalam dan di luar nilai. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi opsi di dalam dan di luar nilai diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam opsi di dalam dan di luar nilai. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa harga pelaksanaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa harga pelaksanaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan opsi di dalam dan di luar nilai dengan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat hasil, kekeliruan khas pembaca adalah tertukar antara mencatat hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa harga pelaksanaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa harga pelaksanaan secara tepat dalam rangkaian opsi di dalam dan di luar nilai. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa harga pelaksanaan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa harga pelaksanaan dalam opsi di dalam dan di luar nilai</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; dimensi hitung terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa harga pelaksanaan dipahami mengikuti pakem cabang Matematika Keuangan — nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Istilah penyusunnya — memeriksa harga pelaksanaan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam opsi di dalam dan di luar nilai. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa harga pelaksanaan bertumpu pada pakem cabang ini: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa harga pelaksanaan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi opsi di dalam dan di luar nilai diambil kasus yang memuat memeriksa harga pelaksanaan, lalu memeriksa harga pelaksanaan dikerjakan mengikuti pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa harga pelaksanaan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa harga pelaksanaan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam opsi di dalam dan di luar nilai. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa harga pelaksanaan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal opsi di dalam dan di luar nilai untuk dipakai pada bab berikutnya, "Batas harga opsi". Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan opsi di dalam dan di luar nilai dengan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa harga pelaksanaan, kekeliruan khas pembaca adalah tertukar antara memeriksa harga pelaksanaan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Batas harga opsi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas harga opsi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian batas harga opsi. Pada akhir subbab, pembaca sanggup membedakan contoh kasus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas harga opsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam batas harga opsi</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; dimensi hitung terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Matematika Keuangan — persamaan Fisher: nominal = riil + inflasi secara gabungan. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas harga opsi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas harga opsi diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem amortisasi efektif bunga menurun lawan sliding pokok tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas harga opsi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian batas harga opsi. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan batas harga opsi dengan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh kasus, kekeliruan khas pembaca adalah tertukar antara contoh kasus dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian batas harga opsi. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas harga opsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam batas harga opsi</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; kerangka kerja terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Matematika Keuangan — cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas harga opsi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas harga opsi diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas harga opsi. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan batas harga opsi dengan pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa hasil, kekeliruan khas pembaca adalah tertukar antara memeriksa hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian batas harga opsi. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas harga opsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam batas harga opsi</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; dimensi hitung terkait: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Matematika Keuangan: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada batas harga opsi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: amortisasi efektif bunga menurun lawan sliding pokok tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas harga opsi. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian batas harga opsi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam batas harga opsi</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; kerangka kerja terkait: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Matematika Keuangan — persamaan Fisher: nominal = riil + inflasi secara gabungan. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada batas harga opsi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas harga opsi diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas harga opsi. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menghitung imbal hasil opsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung imbal hasil opsi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan batas harga opsi dengan pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat hasil, kekeliruan khas pembaca adalah tertukar antara mencatat hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung imbal hasil opsi secara tepat dalam rangkaian batas harga opsi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menghitung imbal hasil opsi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung imbal hasil opsi dalam batas harga opsi</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dimensi hitung terkait: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menghitung imbal hasil opsi dipahami mengikuti pakem cabang Matematika Keuangan — Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Pembaca dikenalkan pada kosakata pokoknya — latihan menghitung imbal hasil opsi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas harga opsi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menghitung imbal hasil opsi bertumpu pada pakem cabang ini: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menghitung imbal hasil opsi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas harga opsi diambil kasus yang memuat latihan menghitung imbal hasil opsi, lalu latihan menghitung imbal hasil opsi dikerjakan mengikuti pakem durasi Macaulay dan convexity, imunisasi Redington sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menghitung imbal hasil opsi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menghitung imbal hasil opsi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas harga opsi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menghitung imbal hasil opsi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas harga opsi untuk dipakai pada bab berikutnya, "Paritas put-call". Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan batas harga opsi dengan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menghitung imbal hasil opsi, kekeliruan khas pembaca adalah tertukar antara latihan menghitung imbal hasil opsi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Paritas put-call</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui hubungan opsi beli jual dan aset dasar; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan paritas put-call sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Hubungan opsi beli jual dan aset dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan opsi beli jual dan aset dasar secara tepat dalam rangkaian paritas put-call. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai hubungan opsi beli jual — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok hubungan opsi beli jual dalam paritas put-call</li>
    <li>Pokok aset dasar pada subbab ini</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; dimensi hitung terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti hubungan opsi beli jual dan aset dasar sebagaimana dirumuskan pakem cabang Matematika Keuangan: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Unsur istilah yang menyusunnya (hubungan opsi beli jual; aset dasar) diurai lebih dulu, sebab kekeliruan pada paritas put-call umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur hubungan opsi beli jual dan aset dasar diringkas oleh pakem cabang berikut: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi hubungan opsi beli jual dan aset dasar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus hubungan opsi beli jual dari awal sampai akhir: rumusan soal, penerapan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i pada hubungan opsi beli jual dan aset dasar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data hubungan opsi beli jual yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang hubungan opsi beli jual dan aset dasar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam paritas put-call. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, hubungan opsi beli jual dan aset dasar meletakkan bekal bagi seluruh rangkaian paritas put-call. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil hubungan opsi beli jual dan aset dasar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada hubungan opsi beli jual dan aset dasar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam paritas put-call. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian paritas put-call. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kasus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam paritas put-call</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; kerangka kerja terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Matematika Keuangan: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada paritas put-call umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: amortisasi efektif bunga menurun lawan sliding pokok tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang paritas put-call yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem durasi Macaulay dan convexity, imunisasi Redington diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam paritas put-call. Ruang subbab sebelumnya ("Hubungan opsi beli jual dan aset dasar") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan opsi beli jual dan aset dasar" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian paritas put-call. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam paritas put-call.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam paritas put-call</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; dimensi hitung terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Matematika Keuangan: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada paritas put-call umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam paritas put-call. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian paritas put-call. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam paritas put-call</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; kerangka kerja terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Matematika Keuangan: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam paritas put-call. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang paritas put-call yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem persamaan Fisher: nominal = riil + inflasi secara gabungan diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam paritas put-call. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menghitung imbal hasil opsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung imbal hasil opsi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung imbal hasil opsi secara tepat dalam rangkaian paritas put-call. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menghitung imbal hasil opsi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung imbal hasil opsi dalam paritas put-call</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dimensi hitung terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menghitung imbal hasil opsi dipahami mengikuti pakem cabang Matematika Keuangan — cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Pembaca dikenalkan pada kosakata pokoknya — latihan menghitung imbal hasil opsi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di paritas put-call, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menghitung imbal hasil opsi bertumpu pada pakem cabang ini: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menghitung imbal hasil opsi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi paritas put-call diambil kasus yang memuat latihan menghitung imbal hasil opsi, lalu latihan menghitung imbal hasil opsi dikerjakan mengikuti pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menghitung imbal hasil opsi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menghitung imbal hasil opsi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam paritas put-call. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa harga pelaksanaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, latihan menghitung imbal hasil opsi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa harga pelaksanaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan paritas put-call dengan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menghitung imbal hasil opsi, kekeliruan khas pembaca adalah tertukar antara latihan menghitung imbal hasil opsi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa harga pelaksanaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa harga pelaksanaan secara tepat dalam rangkaian paritas put-call. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa harga pelaksanaan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa harga pelaksanaan dalam paritas put-call</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; kerangka kerja terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa harga pelaksanaan dipahami mengikuti pakem cabang Matematika Keuangan — cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Pembaca dikenalkan pada kosakata pokoknya — memeriksa harga pelaksanaan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di paritas put-call, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa harga pelaksanaan bertumpu pada pakem cabang ini: persamaan Fisher: nominal = riil + inflasi secara gabungan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa harga pelaksanaan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi paritas put-call diambil kasus yang memuat memeriksa harga pelaksanaan, lalu memeriksa harga pelaksanaan dikerjakan mengikuti pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa harga pelaksanaan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa harga pelaksanaan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini paritas put-call dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menghitung imbal hasil opsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menghitung imbal hasil opsi" sebagai bekal masuk; tanpa bekal itu, memeriksa harga pelaksanaan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal paritas put-call untuk dipakai pada bab berikutnya, "Membuktikan paritas tanpa arbitrase". Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan paritas put-call dengan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa harga pelaksanaan, kekeliruan khas pembaca adalah tertukar antara memeriksa harga pelaksanaan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Membuktikan paritas tanpa arbitrase</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan membuktikan paritas tanpa arbitrase sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian membuktikan paritas tanpa arbitrase. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kasus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam membuktikan paritas tanpa arbitrase</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; dimensi hitung terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Matematika Keuangan — cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam membuktikan paritas tanpa arbitrase. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: amortisasi efektif bunga menurun lawan sliding pokok tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi membuktikan paritas tanpa arbitrase diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem durasi Macaulay dan convexity, imunisasi Redington sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam membuktikan paritas tanpa arbitrase. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian membuktikan paritas tanpa arbitrase. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan membuktikan paritas tanpa arbitrase dengan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian membuktikan paritas tanpa arbitrase. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam membuktikan paritas tanpa arbitrase.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam membuktikan paritas tanpa arbitrase</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; kerangka kerja terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Matematika Keuangan: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada membuktikan paritas tanpa arbitrase umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang membuktikan paritas tanpa arbitrase yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini membuktikan paritas tanpa arbitrase dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem amortisasi efektif bunga menurun lawan sliding pokok tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian membuktikan paritas tanpa arbitrase. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam membuktikan paritas tanpa arbitrase</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; dimensi hitung terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Matematika Keuangan — cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di membuktikan paritas tanpa arbitrase, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: durasi Macaulay dan convexity, imunisasi Redington. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi membuktikan paritas tanpa arbitrase diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini membuktikan paritas tanpa arbitrase dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan membuktikan paritas tanpa arbitrase dengan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian membuktikan paritas tanpa arbitrase. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam membuktikan paritas tanpa arbitrase</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; kerangka kerja terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Matematika Keuangan: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di membuktikan paritas tanpa arbitrase, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam membuktikan paritas tanpa arbitrase. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa harga pelaksanaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa harga pelaksanaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa harga pelaksanaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa harga pelaksanaan secara tepat dalam rangkaian membuktikan paritas tanpa arbitrase. Pada akhir subbab, pembaca sanggup membedakan memeriksa harga pelaksanaan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam membuktikan paritas tanpa arbitrase.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa harga pelaksanaan dalam membuktikan paritas tanpa arbitrase</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dimensi hitung terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa harga pelaksanaan sebagaimana dirumuskan pakem cabang Matematika Keuangan: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Pembaca dikenalkan pada kosakata pokoknya — memeriksa harga pelaksanaan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di membuktikan paritas tanpa arbitrase, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa harga pelaksanaan diringkas oleh pakem cabang berikut: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa harga pelaksanaan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa harga pelaksanaan dari awal sampai akhir: rumusan soal, penerapan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan pada memeriksa harga pelaksanaan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa harga pelaksanaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa harga pelaksanaan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini membuktikan paritas tanpa arbitrase dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa harga pelaksanaan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal membuktikan paritas tanpa arbitrase untuk dipakai pada bab berikutnya, "Tabel imbal hasil opsi". Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa harga pelaksanaan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa harga pelaksanaan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam membuktikan paritas tanpa arbitrase. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Tabel imbal hasil opsi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui kolom harga saham akhir; Kolom imbal hasil; Contoh pengisian; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tabel imbal hasil opsi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kolom harga saham akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom harga saham akhir secara tepat dalam rangkaian tabel imbal hasil opsi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kolom harga saham akhir tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom harga saham akhir dalam tabel imbal hasil opsi</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; dimensi hitung terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kolom harga saham akhir, dibaca persis dalam pakem cabang Matematika Keuangan: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Istilah penyusunnya — kolom harga saham akhir — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tabel imbal hasil opsi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kolom harga saham akhir.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kolom harga saham akhir, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel imbal hasil opsi yang memuat kolom harga saham akhir: diketahui dan ditanyakan ditulis lebih dulu, pakem persamaan Fisher: nominal = riil + inflasi secara gabungan diterapkan pada kolom harga saham akhir baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kolom harga saham akhir diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kolom harga saham akhir, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel imbal hasil opsi. Ruang subbab berikutnya ("Kolom imbal hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kolom harga saham akhir meletakkan bekal bagi seluruh rangkaian tabel imbal hasil opsi. Ke depan, hasilnya diteruskan ke "Kolom imbal hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem durasi Macaulay dan convexity, imunisasi Redington dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kolom harga saham akhir ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Kolom imbal hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom imbal hasil secara tepat dalam rangkaian tabel imbal hasil opsi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kolom imbal hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom imbal hasil dalam tabel imbal hasil opsi</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; kerangka kerja terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kolom imbal hasil sebagaimana dirumuskan pakem cabang Matematika Keuangan: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Pembaca dikenalkan pada kosakata pokoknya — kolom imbal hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel imbal hasil opsi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kolom imbal hasil diringkas oleh pakem cabang berikut: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kolom imbal hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kolom imbal hasil dari awal sampai akhir: rumusan soal, penerapan pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap pada kolom imbal hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kolom imbal hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kolom imbal hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tabel imbal hasil opsi. Ruang subbab sebelumnya ("Kolom harga saham akhir") dan subbab berikutnya ("Contoh pengisian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom harga saham akhir" sebagai bekal masuk; tanpa bekal itu, kolom imbal hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh pengisian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kolom imbal hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kolom imbal hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam tabel imbal hasil opsi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pengisian secara tepat dalam rangkaian tabel imbal hasil opsi. Pada akhir subbab, pembaca sanggup membedakan contoh pengisian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel imbal hasil opsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pengisian dalam tabel imbal hasil opsi</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; dimensi hitung terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh pengisian dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — contoh pengisian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel imbal hasil opsi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh pengisian bertumpu pada pakem cabang ini: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh pengisian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tabel imbal hasil opsi diambil kasus yang memuat contoh pengisian, lalu contoh pengisian dikerjakan mengikuti pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh pengisian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh pengisian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel imbal hasil opsi. Ruang subbab sebelumnya ("Kolom imbal hasil") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom imbal hasil" sebagai bekal masuk; tanpa bekal itu, contoh pengisian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan tabel imbal hasil opsi dengan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh pengisian, kekeliruan khas pembaca adalah tertukar antara contoh pengisian dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian tabel imbal hasil opsi. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel imbal hasil opsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam tabel imbal hasil opsi</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; kerangka kerja terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Matematika Keuangan: persamaan Fisher: nominal = riil + inflasi secara gabungan. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tabel imbal hasil opsi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel imbal hasil opsi yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem durasi Macaulay dan convexity, imunisasi Redington diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel imbal hasil opsi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh pengisian") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pengisian" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian tabel imbal hasil opsi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam tabel imbal hasil opsi</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dimensi hitung terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Matematika Keuangan: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel imbal hasil opsi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel imbal hasil opsi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal tabel imbal hasil opsi untuk dipakai pada bab berikutnya, "Opsi dan waktu jatuh tempo". Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem durasi Macaulay dan convexity, imunisasi Redington; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Opsi dan waktu jatuh tempo</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui pengaruh sisa waktu; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan opsi dan waktu jatuh tempo sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengaruh sisa waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh sisa waktu secara tepat dalam rangkaian opsi dan waktu jatuh tempo. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengaruh sisa waktu — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengaruh sisa waktu dalam opsi dan waktu jatuh tempo</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; dimensi hitung terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengaruh sisa waktu dipahami mengikuti pakem cabang Matematika Keuangan — NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Istilah penyusunnya — pengaruh sisa waktu — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam opsi dan waktu jatuh tempo. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengaruh sisa waktu bertumpu pada pakem cabang ini: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengaruh sisa waktu dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi opsi dan waktu jatuh tempo diambil kasus yang memuat pengaruh sisa waktu, lalu pengaruh sisa waktu dikerjakan mengikuti pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengaruh sisa waktu dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengaruh sisa waktu harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini opsi dan waktu jatuh tempo dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pengaruh sisa waktu meletakkan bekal bagi seluruh rangkaian opsi dan waktu jatuh tempo. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan opsi dan waktu jatuh tempo dengan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pengaruh sisa waktu, kekeliruan khas pembaca adalah tertukar antara pengaruh sisa waktu dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian opsi dan waktu jatuh tempo. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kasus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam opsi dan waktu jatuh tempo</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; kerangka kerja terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Matematika Keuangan: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di opsi dan waktu jatuh tempo, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini opsi dan waktu jatuh tempo dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengaruh sisa waktu") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengaruh sisa waktu" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh kasus rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam opsi dan waktu jatuh tempo. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian opsi dan waktu jatuh tempo. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam opsi dan waktu jatuh tempo.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam opsi dan waktu jatuh tempo</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dimensi hitung terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Matematika Keuangan: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam opsi dan waktu jatuh tempo. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem durasi Macaulay dan convexity, imunisasi Redington pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam opsi dan waktu jatuh tempo. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam opsi dan waktu jatuh tempo. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian opsi dan waktu jatuh tempo. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam opsi dan waktu jatuh tempo</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; kerangka kerja terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Matematika Keuangan: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di opsi dan waktu jatuh tempo, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini opsi dan waktu jatuh tempo dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menghitung imbal hasil opsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung imbal hasil opsi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem persamaan Fisher: nominal = riil + inflasi secara gabungan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung imbal hasil opsi secara tepat dalam rangkaian opsi dan waktu jatuh tempo. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menghitung imbal hasil opsi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung imbal hasil opsi dalam opsi dan waktu jatuh tempo</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; dimensi hitung terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menghitung imbal hasil opsi sebagaimana dirumuskan pakem cabang Matematika Keuangan: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Istilah penyusunnya — latihan menghitung imbal hasil opsi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam opsi dan waktu jatuh tempo. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menghitung imbal hasil opsi diringkas oleh pakem cabang berikut: persamaan Fisher: nominal = riil + inflasi secara gabungan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menghitung imbal hasil opsi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menghitung imbal hasil opsi dari awal sampai akhir: rumusan soal, penerapan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi pada latihan menghitung imbal hasil opsi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menghitung imbal hasil opsi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menghitung imbal hasil opsi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam opsi dan waktu jatuh tempo. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa harga pelaksanaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, latihan menghitung imbal hasil opsi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa harga pelaksanaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menghitung imbal hasil opsi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menghitung imbal hasil opsi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam opsi dan waktu jatuh tempo. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa harga pelaksanaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa harga pelaksanaan secara tepat dalam rangkaian opsi dan waktu jatuh tempo. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa harga pelaksanaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa harga pelaksanaan dalam opsi dan waktu jatuh tempo</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); kerangka kerja terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa harga pelaksanaan sebagaimana dirumuskan pakem cabang Matematika Keuangan: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Istilah penyusunnya — memeriksa harga pelaksanaan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam opsi dan waktu jatuh tempo. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa harga pelaksanaan diringkas oleh pakem cabang berikut: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa harga pelaksanaan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa harga pelaksanaan dari awal sampai akhir: rumusan soal, penerapan pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap pada memeriksa harga pelaksanaan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa harga pelaksanaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa harga pelaksanaan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam opsi dan waktu jatuh tempo. Ruang subbab sebelumnya ("Latihan menghitung imbal hasil opsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menghitung imbal hasil opsi" sebagai bekal masuk; tanpa bekal itu, memeriksa harga pelaksanaan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal opsi dan waktu jatuh tempo untuk dipakai pada bab berikutnya, "Kesalahan umum opsi". Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa harga pelaksanaan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa harga pelaksanaan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam opsi dan waktu jatuh tempo. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum opsi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui mencampur hak dan kewajiban; Salah tanda imbal hasil; Lupa premi; Cara memperbaiki. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kesalahan umum opsi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mencampur hak dan kewajiban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencampur hak dan kewajiban secara tepat dalam rangkaian kesalahan umum opsi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencampur hak — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencampur hak dalam kesalahan umum opsi</li>
    <li>Pokok kewajiban pada subbab ini</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; dimensi hitung terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencampur hak dan kewajiban, dibaca persis dalam pakem cabang Matematika Keuangan: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Unsur istilah yang menyusunnya (mencampur hak; kewajiban) diurai lebih dulu, sebab kekeliruan pada kesalahan umum opsi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: amortisasi efektif bunga menurun lawan sliding pokok tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencampur hak dan kewajiban.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencampur hak dan kewajiban, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum opsi yang memuat mencampur hak: diketahui dan ditanyakan ditulis lebih dulu, pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus diterapkan pada mencampur hak dan kewajiban baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencampur hak diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencampur hak dan kewajiban, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum opsi. Ruang subbab berikutnya ("Salah tanda imbal hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, mencampur hak dan kewajiban meletakkan bekal bagi seluruh rangkaian kesalahan umum opsi. Ke depan, hasilnya diteruskan ke "Salah tanda imbal hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah tanda imbal hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan salah tanda imbal hasil secara tepat dalam rangkaian kesalahan umum opsi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai salah tanda imbal hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tanda imbal hasil dalam kesalahan umum opsi</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; kerangka kerja terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti salah tanda imbal hasil sebagaimana dirumuskan pakem cabang Matematika Keuangan: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Istilah penyusunnya — salah tanda imbal hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum opsi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur salah tanda imbal hasil diringkas oleh pakem cabang berikut: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi salah tanda imbal hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus salah tanda imbal hasil dari awal sampai akhir: rumusan soal, penerapan pakem amortisasi efektif bunga menurun lawan sliding pokok tetap pada salah tanda imbal hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data salah tanda imbal hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang salah tanda imbal hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum opsi. Ruang subbab sebelumnya ("Mencampur hak dan kewajiban") dan subbab berikutnya ("Lupa premi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencampur hak dan kewajiban" sebagai bekal masuk; tanpa bekal itu, salah tanda imbal hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Lupa premi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil salah tanda imbal hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada salah tanda imbal hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kesalahan umum opsi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Lupa premi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lupa premi secara tepat dalam rangkaian kesalahan umum opsi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lupa premi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok lupa premi dalam kesalahan umum opsi</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; dimensi hitung terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lupa premi, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Istilah penyusunnya — lupa premi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum opsi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: amortisasi efektif bunga menurun lawan sliding pokok tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lupa premi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lupa premi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum opsi yang memuat lupa premi: diketahui dan ditanyakan ditulis lebih dulu, pakem durasi Macaulay dan convexity, imunisasi Redington diterapkan pada lupa premi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lupa premi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lupa premi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum opsi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tanda imbal hasil") dan subbab berikutnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tanda imbal hasil" sebagai bekal masuk; tanpa bekal itu, lupa premi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Cara memperbaiki", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara memperbaiki secara tepat dalam rangkaian kesalahan umum opsi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cara memperbaiki tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok cara memperbaiki dalam kesalahan umum opsi</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; kerangka kerja terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cara memperbaiki dipahami mengikuti pakem cabang Matematika Keuangan — cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Unsur istilah yang menyusunnya (cara memperbaiki) diurai lebih dulu, sebab kekeliruan pada kesalahan umum opsi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cara memperbaiki bertumpu pada pakem cabang ini: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cara memperbaiki dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum opsi diambil kasus yang memuat cara memperbaiki, lalu cara memperbaiki dikerjakan mengikuti pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cara memperbaiki dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cara memperbaiki harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum opsi. Ruang subbab sebelumnya ("Lupa premi") dan subbab berikutnya ("Memeriksa harga pelaksanaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Lupa premi" sebagai bekal masuk; tanpa bekal itu, cara memperbaiki kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa harga pelaksanaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan kesalahan umum opsi dengan pakem durasi Macaulay dan convexity, imunisasi Redington; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada cara memperbaiki, kekeliruan khas pembaca adalah tertukar antara cara memperbaiki dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa harga pelaksanaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa harga pelaksanaan secara tepat dalam rangkaian kesalahan umum opsi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa harga pelaksanaan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa harga pelaksanaan dalam kesalahan umum opsi</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dimensi hitung terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa harga pelaksanaan sebagaimana dirumuskan pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Unsur istilah yang menyusunnya (memeriksa harga pelaksanaan) diurai lebih dulu, sebab kekeliruan pada kesalahan umum opsi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa harga pelaksanaan diringkas oleh pakem cabang berikut: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa harga pelaksanaan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa harga pelaksanaan dari awal sampai akhir: rumusan soal, penerapan pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus pada memeriksa harga pelaksanaan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa harga pelaksanaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa harga pelaksanaan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum opsi. Ruang subbab sebelumnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Cara memperbaiki" sebagai bekal masuk; tanpa bekal itu, memeriksa harga pelaksanaan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kesalahan umum opsi untuk dipakai pada bab berikutnya, "Latihan imbal hasil opsi beli". Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa harga pelaksanaan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa harga pelaksanaan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kesalahan umum opsi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan imbal hasil opsi beli</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui soal sederhana; Soal pembanding; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan imbal hasil opsi beli sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal sederhana secara tepat dalam rangkaian latihan imbal hasil opsi beli. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal sederhana — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal sederhana dalam latihan imbal hasil opsi beli</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; dimensi hitung terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal sederhana dipahami mengikuti pakem cabang Matematika Keuangan — perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Istilah penyusunnya — soal sederhana — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan imbal hasil opsi beli. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal sederhana bertumpu pada pakem cabang ini: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal sederhana dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan imbal hasil opsi beli diambil kasus yang memuat soal sederhana, lalu soal sederhana dikerjakan mengikuti pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal sederhana dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal sederhana harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan imbal hasil opsi beli. Ruang subbab berikutnya ("Soal pembanding") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal sederhana meletakkan bekal bagi seluruh rangkaian latihan imbal hasil opsi beli. Ke depan, hasilnya diteruskan ke "Soal pembanding", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan latihan imbal hasil opsi beli dengan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada soal sederhana, kekeliruan khas pembaca adalah tertukar antara soal sederhana dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Soal pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal pembanding secara tepat dalam rangkaian latihan imbal hasil opsi beli. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal pembanding dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal pembanding dalam latihan imbal hasil opsi beli</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; kerangka kerja terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal pembanding, dibaca persis dalam pakem cabang Matematika Keuangan: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Istilah penyusunnya — soal pembanding — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan imbal hasil opsi beli. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal pembanding.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal pembanding, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan imbal hasil opsi beli yang memuat soal pembanding: diketahui dan ditanyakan ditulis lebih dulu, pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi diterapkan pada soal pembanding baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal pembanding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal pembanding, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan imbal hasil opsi beli. Ruang subbab sebelumnya ("Soal sederhana") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal sederhana" sebagai bekal masuk; tanpa bekal itu, soal pembanding kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada soal pembanding ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan imbal hasil opsi beli. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal campuran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan imbal hasil opsi beli</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dimensi hitung terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal campuran, dibaca persis dalam pakem cabang Matematika Keuangan: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Istilah penyusunnya — soal campuran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan imbal hasil opsi beli. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: amortisasi efektif bunga menurun lawan sliding pokok tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal campuran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal campuran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan imbal hasil opsi beli yang memuat soal campuran: diketahui dan ditanyakan ditulis lebih dulu, pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi diterapkan pada soal campuran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal campuran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal campuran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan imbal hasil opsi beli. Ruang subbab sebelumnya ("Soal pembanding") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal pembanding" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem durasi Macaulay dan convexity, imunisasi Redington dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan imbal hasil opsi beli. Pada akhir subbab, pembaca sanggup membedakan pembahasan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan imbal hasil opsi beli.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan imbal hasil opsi beli</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; kerangka kerja terkait: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pembahasan sebagaimana dirumuskan pakem cabang Matematika Keuangan: persamaan Fisher: nominal = riil + inflasi secara gabungan. Istilah penyusunnya — pembahasan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan imbal hasil opsi beli. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pembahasan diringkas oleh pakem cabang berikut: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pembahasan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pembahasan dari awal sampai akhir: rumusan soal, penerapan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi pada pembahasan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pembahasan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pembahasan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan imbal hasil opsi beli dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pembahasan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian latihan imbal hasil opsi beli. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam latihan imbal hasil opsi beli</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; dimensi hitung terkait: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Matematika Keuangan: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan imbal hasil opsi beli. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem amortisasi efektif bunga menurun lawan sliding pokok tetap pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan imbal hasil opsi beli. Ruang subbab sebelumnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan imbal hasil opsi beli untuk dipakai pada bab berikutnya, "Latihan imbal hasil opsi jual". Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan imbal hasil opsi beli. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan imbal hasil opsi jual</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui soal sederhana; Soal pembanding; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan imbal hasil opsi jual sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal sederhana secara tepat dalam rangkaian latihan imbal hasil opsi jual. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok soal sederhana tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal sederhana dalam latihan imbal hasil opsi jual</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dimensi hitung terkait: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal sederhana dipahami mengikuti pakem cabang Matematika Keuangan — cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Unsur istilah yang menyusunnya (soal sederhana) diurai lebih dulu, sebab kekeliruan pada latihan imbal hasil opsi jual umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal sederhana bertumpu pada pakem cabang ini: persamaan Fisher: nominal = riil + inflasi secara gabungan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal sederhana dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan imbal hasil opsi jual diambil kasus yang memuat soal sederhana, lalu soal sederhana dikerjakan mengikuti pakem durasi Macaulay dan convexity, imunisasi Redington sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal sederhana dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal sederhana harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan imbal hasil opsi jual. Ruang subbab berikutnya ("Soal pembanding") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal sederhana meletakkan bekal bagi seluruh rangkaian latihan imbal hasil opsi jual. Ke depan, hasilnya diteruskan ke "Soal pembanding", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan latihan imbal hasil opsi jual dengan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada soal sederhana, kekeliruan khas pembaca adalah tertukar antara soal sederhana dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Soal pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal pembanding secara tepat dalam rangkaian latihan imbal hasil opsi jual. Pada akhir subbab, pembaca sanggup membedakan soal pembanding dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan imbal hasil opsi jual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal pembanding dalam latihan imbal hasil opsi jual</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; kerangka kerja terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal pembanding, dibaca persis dalam pakem cabang Matematika Keuangan: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Istilah penyusunnya — soal pembanding — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan imbal hasil opsi jual. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal pembanding.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal pembanding, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan imbal hasil opsi jual yang memuat soal pembanding: diketahui dan ditanyakan ditulis lebih dulu, pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik diterapkan pada soal pembanding baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal pembanding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal pembanding, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan imbal hasil opsi jual. Ruang subbab sebelumnya ("Soal sederhana") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal sederhana" sebagai bekal masuk; tanpa bekal itu, soal pembanding kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada soal pembanding ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan imbal hasil opsi jual. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok soal campuran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan imbal hasil opsi jual</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dimensi hitung terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal campuran dipahami mengikuti pakem cabang Matematika Keuangan — amortisasi efektif bunga menurun lawan sliding pokok tetap. Pembaca dikenalkan pada kosakata pokoknya — soal campuran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan imbal hasil opsi jual, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal campuran bertumpu pada pakem cabang ini: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal campuran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan imbal hasil opsi jual diambil kasus yang memuat soal campuran, lalu soal campuran dikerjakan mengikuti pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal campuran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal campuran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan imbal hasil opsi jual. Ruang subbab sebelumnya ("Soal pembanding") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal pembanding" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan latihan imbal hasil opsi jual dengan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada soal campuran, kekeliruan khas pembaca adalah tertukar antara soal campuran dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan imbal hasil opsi jual. Pada akhir subbab, pembaca sanggup membedakan pembahasan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan imbal hasil opsi jual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan imbal hasil opsi jual</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; kerangka kerja terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pembahasan sebagaimana dirumuskan pakem cabang Matematika Keuangan: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Unsur istilah yang menyusunnya (pembahasan) diurai lebih dulu, sebab kekeliruan pada latihan imbal hasil opsi jual umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pembahasan diringkas oleh pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pembahasan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pembahasan dari awal sampai akhir: rumusan soal, penerapan pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap pada pembahasan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pembahasan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pembahasan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan imbal hasil opsi jual dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Latihan menghitung imbal hasil opsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung imbal hasil opsi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pembahasan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung imbal hasil opsi secara tepat dalam rangkaian latihan imbal hasil opsi jual. Pada akhir subbab, pembaca sanggup membedakan latihan menghitung imbal hasil opsi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan imbal hasil opsi jual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung imbal hasil opsi dalam latihan imbal hasil opsi jual</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; dimensi hitung terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menghitung imbal hasil opsi dipahami mengikuti pakem cabang Matematika Keuangan — nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Pembaca dikenalkan pada kosakata pokoknya — latihan menghitung imbal hasil opsi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan imbal hasil opsi jual, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menghitung imbal hasil opsi bertumpu pada pakem cabang ini: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menghitung imbal hasil opsi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan imbal hasil opsi jual diambil kasus yang memuat latihan menghitung imbal hasil opsi, lalu latihan menghitung imbal hasil opsi dikerjakan mengikuti pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menghitung imbal hasil opsi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menghitung imbal hasil opsi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan imbal hasil opsi jual. Ruang subbab sebelumnya ("Pembahasan") dan subbab berikutnya ("Memeriksa harga pelaksanaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, latihan menghitung imbal hasil opsi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa harga pelaksanaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan latihan imbal hasil opsi jual dengan pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menghitung imbal hasil opsi, kekeliruan khas pembaca adalah tertukar antara latihan menghitung imbal hasil opsi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa harga pelaksanaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa harga pelaksanaan secara tepat dalam rangkaian latihan imbal hasil opsi jual. Pada akhir subbab, pembaca sanggup membedakan memeriksa harga pelaksanaan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan imbal hasil opsi jual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa harga pelaksanaan dalam latihan imbal hasil opsi jual</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; kerangka kerja terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa harga pelaksanaan sebagaimana dirumuskan pakem cabang Matematika Keuangan: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Pembaca dikenalkan pada kosakata pokoknya — memeriksa harga pelaksanaan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan imbal hasil opsi jual, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa harga pelaksanaan diringkas oleh pakem cabang berikut: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa harga pelaksanaan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa harga pelaksanaan dari awal sampai akhir: rumusan soal, penerapan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i pada memeriksa harga pelaksanaan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa harga pelaksanaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa harga pelaksanaan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan imbal hasil opsi jual dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menghitung imbal hasil opsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menghitung imbal hasil opsi" sebagai bekal masuk; tanpa bekal itu, memeriksa harga pelaksanaan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan imbal hasil opsi jual untuk dipakai pada bab berikutnya, "Soal cerita membeli opsi". Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem durasi Macaulay dan convexity, imunisasi Redington; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa harga pelaksanaan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa harga pelaksanaan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan imbal hasil opsi jual. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita membeli opsi</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui membaca penawaran; Menghitung; Menyimpulkan; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan soal cerita membeli opsi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca penawaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca penawaran secara tepat dalam rangkaian soal cerita membeli opsi. Pada akhir subbab, pembaca sanggup membedakan membaca penawaran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita membeli opsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca penawaran dalam soal cerita membeli opsi</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; dimensi hitung terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membaca penawaran sebagaimana dirumuskan pakem cabang Matematika Keuangan: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Unsur istilah yang menyusunnya (membaca penawaran) diurai lebih dulu, sebab kekeliruan pada soal cerita membeli opsi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membaca penawaran diringkas oleh pakem cabang berikut: amortisasi efektif bunga menurun lawan sliding pokok tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi membaca penawaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus membaca penawaran dari awal sampai akhir: rumusan soal, penerapan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) pada membaca penawaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data membaca penawaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang membaca penawaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita membeli opsi. Ruang subbab berikutnya ("Menghitung") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca penawaran meletakkan bekal bagi seluruh rangkaian soal cerita membeli opsi. Ke depan, hasilnya diteruskan ke "Menghitung", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membaca penawaran sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung secara tepat dalam rangkaian soal cerita membeli opsi. Pada akhir subbab, pembaca sanggup membedakan menghitung dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita membeli opsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghitung dalam soal cerita membeli opsi</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; kerangka kerja terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menghitung dipahami mengikuti pakem cabang Matematika Keuangan — nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Pembaca dikenalkan pada kosakata pokoknya — menghitung — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita membeli opsi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menghitung bertumpu pada pakem cabang ini: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menghitung dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi soal cerita membeli opsi diambil kasus yang memuat menghitung, lalu menghitung dikerjakan mengikuti pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menghitung dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menghitung harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini soal cerita membeli opsi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Membaca penawaran") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca penawaran" sebagai bekal masuk; tanpa bekal itu, menghitung kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan soal cerita membeli opsi dengan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menghitung, kekeliruan khas pembaca adalah tertukar antara menghitung dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian soal cerita membeli opsi. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita membeli opsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam soal cerita membeli opsi</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dimensi hitung terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Matematika Keuangan: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada soal cerita membeli opsi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita membeli opsi. Ruang subbab sebelumnya ("Menghitung") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menghitung" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem durasi Macaulay dan convexity, imunisasi Redington; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyimpulkan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam soal cerita membeli opsi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian soal cerita membeli opsi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam soal cerita membeli opsi</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; kerangka kerja terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Istilah penyusunnya — memeriksa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita membeli opsi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan Fisher: nominal = riil + inflasi secara gabungan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita membeli opsi yang memuat memeriksa: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i diterapkan pada memeriksa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita membeli opsi. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa harga pelaksanaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa harga pelaksanaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan Fisher: nominal = riil + inflasi secara gabungan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa harga pelaksanaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa harga pelaksanaan secara tepat dalam rangkaian soal cerita membeli opsi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa harga pelaksanaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa harga pelaksanaan dalam soal cerita membeli opsi</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; dimensi hitung terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa harga pelaksanaan, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — memeriksa harga pelaksanaan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita membeli opsi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa harga pelaksanaan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa harga pelaksanaan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita membeli opsi yang memuat memeriksa harga pelaksanaan: diketahui dan ditanyakan ditulis lebih dulu, pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask diterapkan pada memeriksa harga pelaksanaan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa harga pelaksanaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa harga pelaksanaan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita membeli opsi. Ruang subbab sebelumnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, memeriksa harga pelaksanaan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal soal cerita membeli opsi untuk dipakai pada bab berikutnya, "Menaksir premi wajar". Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem amortisasi efektif bunga menurun lawan sliding pokok tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa harga pelaksanaan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir premi wajar</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui contoh pembanding; Memeriksa kewajaran; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan menaksir premi wajar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pembanding secara tepat dalam rangkaian menaksir premi wajar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh pembanding — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pembanding dalam menaksir premi wajar</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dimensi hitung terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh pembanding, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Istilah penyusunnya — contoh pembanding — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menaksir premi wajar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan Fisher: nominal = riil + inflasi secara gabungan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh pembanding.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh pembanding, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir premi wajar yang memuat contoh pembanding: diketahui dan ditanyakan ditulis lebih dulu, pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap diterapkan pada contoh pembanding baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh pembanding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh pembanding, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir premi wajar. Ruang subbab berikutnya ("Memeriksa kewajaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh pembanding meletakkan bekal bagi seluruh rangkaian menaksir premi wajar. Ke depan, hasilnya diteruskan ke "Memeriksa kewajaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem amortisasi efektif bunga menurun lawan sliding pokok tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh pembanding ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan Fisher: nominal = riil + inflasi secara gabungan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kewajaran secara tepat dalam rangkaian menaksir premi wajar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kewajaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kewajaran dalam menaksir premi wajar</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; kerangka kerja terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kewajaran sebagaimana dirumuskan pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Unsur istilah yang menyusunnya (memeriksa kewajaran) diurai lebih dulu, sebab kekeliruan pada menaksir premi wajar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kewajaran diringkas oleh pakem cabang berikut: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kewajaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kewajaran dari awal sampai akhir: rumusan soal, penerapan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i pada memeriksa kewajaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kewajaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kewajaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir premi wajar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh pembanding") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pembanding" sebagai bekal masuk; tanpa bekal itu, memeriksa kewajaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kewajaran sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa kewajaran rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam menaksir premi wajar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian menaksir premi wajar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam menaksir premi wajar</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dimensi hitung terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada menaksir premi wajar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan Fisher: nominal = riil + inflasi secara gabungan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir premi wajar yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir premi wajar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa kewajaran") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa kewajaran" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan Fisher: nominal = riil + inflasi secara gabungan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian menaksir premi wajar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam menaksir premi wajar</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; kerangka kerja terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Matematika Keuangan — obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menaksir premi wajar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir premi wajar diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir premi wajar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menghitung imbal hasil opsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung imbal hasil opsi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan menaksir premi wajar dengan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung imbal hasil opsi secara tepat dalam rangkaian menaksir premi wajar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menghitung imbal hasil opsi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung imbal hasil opsi dalam menaksir premi wajar</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; dimensi hitung terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menghitung imbal hasil opsi, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Pembaca dikenalkan pada kosakata pokoknya — latihan menghitung imbal hasil opsi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir premi wajar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menghitung imbal hasil opsi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menghitung imbal hasil opsi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir premi wajar yang memuat latihan menghitung imbal hasil opsi: diketahui dan ditanyakan ditulis lebih dulu, pakem durasi Macaulay dan convexity, imunisasi Redington diterapkan pada latihan menghitung imbal hasil opsi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menghitung imbal hasil opsi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menghitung imbal hasil opsi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir premi wajar. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menghitung imbal hasil opsi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal menaksir premi wajar untuk dipakai pada bab berikutnya, "Paritas dan peluang arbitrase". Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menghitung imbal hasil opsi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Paritas dan peluang arbitrase</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan paritas dan peluang arbitrase sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian paritas dan peluang arbitrase. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kasus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam paritas dan peluang arbitrase</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dimensi hitung terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Matematika Keuangan: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada paritas dan peluang arbitrase umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang paritas dan peluang arbitrase yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem durasi Macaulay dan convexity, imunisasi Redington diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam paritas dan peluang arbitrase. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian paritas dan peluang arbitrase. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh kasus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian paritas dan peluang arbitrase. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam paritas dan peluang arbitrase</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; kerangka kerja terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Matematika Keuangan — cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di paritas dan peluang arbitrase, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: durasi Macaulay dan convexity, imunisasi Redington. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi paritas dan peluang arbitrase diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini paritas dan peluang arbitrase dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan paritas dan peluang arbitrase dengan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian paritas dan peluang arbitrase. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam paritas dan peluang arbitrase.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam paritas dan peluang arbitrase</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; dimensi hitung terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Matematika Keuangan — cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam paritas dan peluang arbitrase. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: durasi Macaulay dan convexity, imunisasi Redington. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi paritas dan peluang arbitrase diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem amortisasi efektif bunga menurun lawan sliding pokok tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini paritas dan peluang arbitrase dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan paritas dan peluang arbitrase dengan pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian paritas dan peluang arbitrase. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam paritas dan peluang arbitrase</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; kerangka kerja terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Matematika Keuangan: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam paritas dan peluang arbitrase. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: amortisasi efektif bunga menurun lawan sliding pokok tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini paritas dan peluang arbitrase dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menghitung imbal hasil opsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung imbal hasil opsi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung imbal hasil opsi secara tepat dalam rangkaian paritas dan peluang arbitrase. Pada akhir subbab, pembaca sanggup membedakan latihan menghitung imbal hasil opsi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam paritas dan peluang arbitrase.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung imbal hasil opsi dalam paritas dan peluang arbitrase</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; dimensi hitung terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menghitung imbal hasil opsi dipahami mengikuti pakem cabang Matematika Keuangan — cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Unsur istilah yang menyusunnya (latihan menghitung imbal hasil opsi) diurai lebih dulu, sebab kekeliruan pada paritas dan peluang arbitrase umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menghitung imbal hasil opsi bertumpu pada pakem cabang ini: amortisasi efektif bunga menurun lawan sliding pokok tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menghitung imbal hasil opsi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi paritas dan peluang arbitrase diambil kasus yang memuat latihan menghitung imbal hasil opsi, lalu latihan menghitung imbal hasil opsi dikerjakan mengikuti pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menghitung imbal hasil opsi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menghitung imbal hasil opsi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam paritas dan peluang arbitrase. Ruang subbab sebelumnya ("Mencatat hasil") dan subbab berikutnya ("Memeriksa harga pelaksanaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menghitung imbal hasil opsi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa harga pelaksanaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan paritas dan peluang arbitrase dengan pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menghitung imbal hasil opsi, kekeliruan khas pembaca adalah tertukar antara latihan menghitung imbal hasil opsi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa harga pelaksanaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa harga pelaksanaan secara tepat dalam rangkaian paritas dan peluang arbitrase. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa harga pelaksanaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa harga pelaksanaan dalam paritas dan peluang arbitrase</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; kerangka kerja terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa harga pelaksanaan, dibaca persis dalam pakem cabang Matematika Keuangan: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Pembaca dikenalkan pada kosakata pokoknya — memeriksa harga pelaksanaan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di paritas dan peluang arbitrase, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan Fisher: nominal = riil + inflasi secara gabungan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa harga pelaksanaan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa harga pelaksanaan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang paritas dan peluang arbitrase yang memuat memeriksa harga pelaksanaan: diketahui dan ditanyakan ditulis lebih dulu, pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask diterapkan pada memeriksa harga pelaksanaan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa harga pelaksanaan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa harga pelaksanaan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam paritas dan peluang arbitrase. Ruang subbab sebelumnya ("Latihan menghitung imbal hasil opsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menghitung imbal hasil opsi" sebagai bekal masuk; tanpa bekal itu, memeriksa harga pelaksanaan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal paritas dan peluang arbitrase untuk dipakai pada bab berikutnya, "Gabungan imbal hasil dan paritas". Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa harga pelaksanaan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan Fisher: nominal = riil + inflasi secara gabungan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan imbal hasil dan paritas</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui membaca soal; Menghitung; Memeriksa; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gabungan imbal hasil dan paritas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca soal secara tepat dalam rangkaian gabungan imbal hasil dan paritas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil membaca soal dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca soal dalam gabungan imbal hasil dan paritas</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dimensi hitung terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membaca soal sebagaimana dirumuskan pakem cabang Matematika Keuangan: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Istilah penyusunnya — membaca soal — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gabungan imbal hasil dan paritas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membaca soal diringkas oleh pakem cabang berikut: persamaan Fisher: nominal = riil + inflasi secara gabungan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi membaca soal pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus membaca soal dari awal sampai akhir: rumusan soal, penerapan pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik pada membaca soal, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data membaca soal yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang membaca soal dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gabungan imbal hasil dan paritas dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Menghitung") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca soal meletakkan bekal bagi seluruh rangkaian gabungan imbal hasil dan paritas. Ke depan, hasilnya diteruskan ke "Menghitung", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membaca soal sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada membaca soal rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gabungan imbal hasil dan paritas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung secara tepat dalam rangkaian gabungan imbal hasil dan paritas. Pada akhir subbab, pembaca sanggup membedakan menghitung dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gabungan imbal hasil dan paritas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghitung dalam gabungan imbal hasil dan paritas</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; kerangka kerja terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menghitung sebagaimana dirumuskan pakem cabang Matematika Keuangan: persamaan Fisher: nominal = riil + inflasi secara gabungan. Pembaca dikenalkan pada kosakata pokoknya — menghitung — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gabungan imbal hasil dan paritas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menghitung diringkas oleh pakem cabang berikut: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menghitung pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menghitung dari awal sampai akhir: rumusan soal, penerapan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i pada menghitung, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menghitung yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menghitung dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gabungan imbal hasil dan paritas. Ruang subbab sebelumnya ("Membaca soal") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca soal" sebagai bekal masuk; tanpa bekal itu, menghitung kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menghitung sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menghitung rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gabungan imbal hasil dan paritas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian gabungan imbal hasil dan paritas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam gabungan imbal hasil dan paritas</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dimensi hitung terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa dipahami mengikuti pakem cabang Matematika Keuangan — persamaan Fisher: nominal = riil + inflasi secara gabungan. Pembaca dikenalkan pada kosakata pokoknya — memeriksa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gabungan imbal hasil dan paritas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa bertumpu pada pakem cabang ini: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gabungan imbal hasil dan paritas diambil kasus yang memuat memeriksa, lalu memeriksa dikerjakan mengikuti pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gabungan imbal hasil dan paritas. Ruang subbab sebelumnya ("Menghitung") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menghitung" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan gabungan imbal hasil dan paritas dengan pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa, kekeliruan khas pembaca adalah tertukar antara memeriksa dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian gabungan imbal hasil dan paritas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam gabungan imbal hasil dan paritas</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; kerangka kerja terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Matematika Keuangan — cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada gabungan imbal hasil dan paritas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: persamaan Fisher: nominal = riil + inflasi secara gabungan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gabungan imbal hasil dan paritas diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gabungan imbal hasil dan paritas. Ruang subbab sebelumnya ("Memeriksa") dan subbab berikutnya ("Memeriksa harga pelaksanaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa harga pelaksanaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan gabungan imbal hasil dan paritas dengan pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan, kekeliruan khas pembaca adalah tertukar antara menyimpulkan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa harga pelaksanaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa harga pelaksanaan secara tepat dalam rangkaian gabungan imbal hasil dan paritas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa harga pelaksanaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa harga pelaksanaan dalam gabungan imbal hasil dan paritas</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; dimensi hitung terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa harga pelaksanaan dipahami mengikuti pakem cabang Matematika Keuangan — persamaan Fisher: nominal = riil + inflasi secara gabungan. Istilah penyusunnya — memeriksa harga pelaksanaan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gabungan imbal hasil dan paritas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa harga pelaksanaan bertumpu pada pakem cabang ini: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa harga pelaksanaan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gabungan imbal hasil dan paritas diambil kasus yang memuat memeriksa harga pelaksanaan, lalu memeriksa harga pelaksanaan dikerjakan mengikuti pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa harga pelaksanaan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa harga pelaksanaan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gabungan imbal hasil dan paritas. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, memeriksa harga pelaksanaan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gabungan imbal hasil dan paritas untuk dipakai pada bab berikutnya, "Kajian kasus strategi opsi sederhana". Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan gabungan imbal hasil dan paritas dengan pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa harga pelaksanaan, kekeliruan khas pembaca adalah tertukar antara memeriksa harga pelaksanaan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus strategi opsi sederhana</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Opsi: Konsep, Payoff, dan Paritas Put-Call" (Bidang Matematika, cabang Matematika Keuangan, kelompok 06. Pengantar Instrumen Derivatif). Isi bab bergerak melalui membaca data pasar; Menghitung; Menyimpulkan; Menyusun laporan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kajian kasus strategi opsi sederhana sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data pasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca data pasar secara tepat dalam rangkaian kajian kasus strategi opsi sederhana. Pada akhir subbab, pembaca sanggup membedakan membaca data pasar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kajian kasus strategi opsi sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data pasar dalam kajian kasus strategi opsi sederhana</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dimensi hitung terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: membaca data pasar dipahami mengikuti pakem cabang Matematika Keuangan — suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Unsur istilah yang menyusunnya (membaca data pasar) diurai lebih dulu, sebab kekeliruan pada kajian kasus strategi opsi sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada membaca data pasar bertumpu pada pakem cabang ini: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal membaca data pasar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus strategi opsi sederhana diambil kasus yang memuat membaca data pasar, lalu membaca data pasar dikerjakan mengikuti pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data membaca data pasar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga membaca data pasar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus strategi opsi sederhana. Ruang subbab berikutnya ("Menghitung") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca data pasar meletakkan bekal bagi seluruh rangkaian kajian kasus strategi opsi sederhana. Ke depan, hasilnya diteruskan ke "Menghitung", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan kajian kasus strategi opsi sederhana dengan pakem durasi Macaulay dan convexity, imunisasi Redington; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada membaca data pasar, kekeliruan khas pembaca adalah tertukar antara membaca data pasar dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung secara tepat dalam rangkaian kajian kasus strategi opsi sederhana. Pada akhir subbab, pembaca sanggup membedakan menghitung dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kajian kasus strategi opsi sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghitung dalam kajian kasus strategi opsi sederhana</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; kerangka kerja terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menghitung dipahami mengikuti pakem cabang Matematika Keuangan — nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Unsur istilah yang menyusunnya (menghitung) diurai lebih dulu, sebab kekeliruan pada kajian kasus strategi opsi sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menghitung bertumpu pada pakem cabang ini: durasi Macaulay dan convexity, imunisasi Redington. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menghitung dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus strategi opsi sederhana diambil kasus yang memuat menghitung, lalu menghitung dikerjakan mengikuti pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menghitung dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menghitung harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus strategi opsi sederhana dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Membaca data pasar") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca data pasar" sebagai bekal masuk; tanpa bekal itu, menghitung kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan kajian kasus strategi opsi sederhana dengan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menghitung, kekeliruan khas pembaca adalah tertukar antara menghitung dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian kajian kasus strategi opsi sederhana. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kajian kasus strategi opsi sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam kajian kasus strategi opsi sederhana</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; dimensi hitung terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus strategi opsi sederhana. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: persamaan Fisher: nominal = riil + inflasi secara gabungan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus strategi opsi sederhana. Ruang subbab sebelumnya ("Menghitung") dan subbab berikutnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menghitung" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyusun laporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyimpulkan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kajian kasus strategi opsi sederhana. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun laporan secara tepat dalam rangkaian kajian kasus strategi opsi sederhana. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyusun laporan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun laporan dalam kajian kasus strategi opsi sederhana</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; kerangka kerja terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyusun laporan dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — menyusun laporan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus strategi opsi sederhana. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyusun laporan bertumpu pada pakem cabang ini: amortisasi efektif bunga menurun lawan sliding pokok tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyusun laporan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus strategi opsi sederhana diambil kasus yang memuat menyusun laporan, lalu menyusun laporan dikerjakan mengikuti pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyusun laporan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyusun laporan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus strategi opsi sederhana. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, menyusun laporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan kajian kasus strategi opsi sederhana dengan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyusun laporan, kekeliruan khas pembaca adalah tertukar antara menyusun laporan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian kajian kasus strategi opsi sederhana. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam kajian kasus strategi opsi sederhana</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; dimensi hitung terkait: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Matematika Keuangan — perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus strategi opsi sederhana, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: durasi Macaulay dan convexity, imunisasi Redington. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus strategi opsi sederhana diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus strategi opsi sederhana dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun laporan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok 06. Pengantar Instrumen Derivatif. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan kajian kasus strategi opsi sederhana dengan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
