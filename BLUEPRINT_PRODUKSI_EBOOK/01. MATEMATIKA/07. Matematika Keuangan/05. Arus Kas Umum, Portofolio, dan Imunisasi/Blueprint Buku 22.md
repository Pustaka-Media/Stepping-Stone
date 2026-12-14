<h1>Duration dan Convexity</h1>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Batas Cakupan:</strong> duration dan convexity — Macaulay serta termodifikasi, kelengkungan, dan aproksimasi perubahan harga obligasi akibat perubahan suku bunga; harga obligasi dasar menjadi milik Buku 14 dan Buku 15, kurva yield beserta spot-forward menjadi milik Buku 23, imunisasi yang memakai ukuran ini menjadi milik Buku 24, penurunan turunan fungsi harga secara analitik menjadi milik cabang Calculus Buku 01–08.</p>

<details>
<summary><h2>Bab 1: Gagasan durasi</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui rata-rata waktu tertimbang arus; Contoh obligasi berkupon; Memeriksa waktu tiap arus; Menyimpulkan kepekaan harga. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gagasan durasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Rata-rata waktu tertimbang arus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rata-rata waktu tertimbang arus secara tepat dalam rangkaian gagasan durasi. Pada akhir subbab, pembaca sanggup membedakan rata-rata waktu tertimbang arus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan durasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok rata-rata waktu tertimbang arus dalam gagasan durasi</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dimensi hitung terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rata-rata waktu tertimbang arus sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — rata-rata waktu tertimbang arus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gagasan durasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rata-rata waktu tertimbang arus diringkas oleh pakem cabang berikut: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rata-rata waktu tertimbang arus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rata-rata waktu tertimbang arus dari awal sampai akhir: rumusan soal, penerapan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i pada rata-rata waktu tertimbang arus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rata-rata waktu tertimbang arus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rata-rata waktu tertimbang arus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan durasi. Ruang subbab berikutnya ("Contoh obligasi berkupon") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, rata-rata waktu tertimbang arus meletakkan bekal bagi seluruh rangkaian gagasan durasi. Ke depan, hasilnya diteruskan ke "Contoh obligasi berkupon", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rata-rata waktu tertimbang arus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Contoh obligasi berkupon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh obligasi berkupon secara tepat dalam rangkaian gagasan durasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh obligasi berkupon tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh obligasi berkupon dalam gagasan durasi</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; kerangka kerja terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh obligasi berkupon, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (contoh obligasi berkupon) diurai lebih dulu, sebab kekeliruan pada gagasan durasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh obligasi berkupon.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh obligasi berkupon, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan durasi yang memuat contoh obligasi berkupon: diketahui dan ditanyakan ditulis lebih dulu, pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik diterapkan pada contoh obligasi berkupon baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh obligasi berkupon diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh obligasi berkupon, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan durasi. Ruang subbab sebelumnya ("Rata-rata waktu tertimbang arus") dan subbab berikutnya ("Memeriksa waktu tiap arus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Rata-rata waktu tertimbang arus" sebagai bekal masuk; tanpa bekal itu, contoh obligasi berkupon kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa waktu tiap arus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh obligasi berkupon ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa waktu tiap arus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa waktu tiap arus secara tepat dalam rangkaian gagasan durasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa waktu tiap arus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa waktu tiap arus dalam gagasan durasi</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; dimensi hitung terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa waktu tiap arus sebagaimana dirumuskan pakem cabang Matematika Keuangan: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Istilah penyusunnya — memeriksa waktu tiap arus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan durasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa waktu tiap arus diringkas oleh pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa waktu tiap arus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa waktu tiap arus dari awal sampai akhir: rumusan soal, penerapan pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask pada memeriksa waktu tiap arus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa waktu tiap arus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa waktu tiap arus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan durasi. Ruang subbab sebelumnya ("Contoh obligasi berkupon") dan subbab berikutnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh obligasi berkupon" sebagai bekal masuk; tanpa bekal itu, memeriksa waktu tiap arus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan kepekaan harga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa waktu tiap arus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan kepekaan harga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan kepekaan harga secara tepat dalam rangkaian gagasan durasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan kepekaan harga — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan kepekaan harga dalam gagasan durasi</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; kerangka kerja terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan kepekaan harga, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan kepekaan harga — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gagasan durasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan kepekaan harga.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan kepekaan harga, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan durasi yang memuat menyimpulkan kepekaan harga: diketahui dan ditanyakan ditulis lebih dulu, pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik diterapkan pada menyimpulkan kepekaan harga baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan kepekaan harga diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan kepekaan harga, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan durasi. Ruang subbab sebelumnya ("Memeriksa waktu tiap arus") dan subbab berikutnya ("Latihan menghitung durasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa waktu tiap arus" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kepekaan harga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung durasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan kepekaan harga ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung durasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung durasi secara tepat dalam rangkaian gagasan durasi. Pada akhir subbab, pembaca sanggup membedakan latihan menghitung durasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan durasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung durasi dalam gagasan durasi</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; dimensi hitung terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menghitung durasi, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — latihan menghitung durasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gagasan durasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menghitung durasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menghitung durasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan durasi yang memuat latihan menghitung durasi: diketahui dan ditanyakan ditulis lebih dulu, pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel diterapkan pada latihan menghitung durasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menghitung durasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menghitung durasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan durasi. Ruang subbab sebelumnya ("Menyimpulkan kepekaan harga") dan subbab berikutnya ("Memeriksa arus obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan kepekaan harga" sebagai bekal masuk; tanpa bekal itu, latihan menghitung durasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa arus obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menghitung durasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa arus obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa arus obligasi secara tepat dalam rangkaian gagasan durasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa arus obligasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa arus obligasi dalam gagasan durasi</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; kerangka kerja terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa arus obligasi sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (memeriksa arus obligasi) diurai lebih dulu, sebab kekeliruan pada gagasan durasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa arus obligasi diringkas oleh pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa arus obligasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa arus obligasi dari awal sampai akhir: rumusan soal, penerapan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan pada memeriksa arus obligasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa arus obligasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa arus obligasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan durasi. Ruang subbab sebelumnya ("Latihan menghitung durasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menghitung durasi" sebagai bekal masuk; tanpa bekal itu, memeriksa arus obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gagasan durasi untuk dipakai pada bab berikutnya, "Durasi Macaulay". Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa arus obligasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa arus obligasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gagasan durasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Durasi Macaulay</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui rumus rata-rata waktu; Contoh obligasi berkupon; Memeriksa waktu tiap arus; Menyimpulkan kepekaan harga. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan durasi Macaulay sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Rumus rata-rata waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rumus rata-rata waktu secara tepat dalam rangkaian durasi Macaulay. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil rumus rata-rata waktu dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok rumus rata-rata waktu dalam durasi Macaulay</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dimensi hitung terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rumus rata-rata waktu dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — rumus rata-rata waktu — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam durasi Macaulay. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rumus rata-rata waktu bertumpu pada pakem cabang ini: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rumus rata-rata waktu dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi durasi Macaulay diambil kasus yang memuat rumus rata-rata waktu, lalu rumus rata-rata waktu dikerjakan mengikuti pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rumus rata-rata waktu dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rumus rata-rata waktu harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini durasi Macaulay dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh obligasi berkupon") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, rumus rata-rata waktu meletakkan bekal bagi seluruh rangkaian durasi Macaulay. Ke depan, hasilnya diteruskan ke "Contoh obligasi berkupon", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan durasi Macaulay dengan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada rumus rata-rata waktu, kekeliruan khas pembaca adalah tertukar antara rumus rata-rata waktu dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Contoh obligasi berkupon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh obligasi berkupon secara tepat dalam rangkaian durasi Macaulay. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh obligasi berkupon tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh obligasi berkupon dalam durasi Macaulay</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; kerangka kerja terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh obligasi berkupon, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (contoh obligasi berkupon) diurai lebih dulu, sebab kekeliruan pada durasi Macaulay umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh obligasi berkupon.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh obligasi berkupon, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang durasi Macaulay yang memuat contoh obligasi berkupon: diketahui dan ditanyakan ditulis lebih dulu, pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask diterapkan pada contoh obligasi berkupon baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh obligasi berkupon diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh obligasi berkupon, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini durasi Macaulay dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Rumus rata-rata waktu") dan subbab berikutnya ("Memeriksa waktu tiap arus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Rumus rata-rata waktu" sebagai bekal masuk; tanpa bekal itu, contoh obligasi berkupon kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa waktu tiap arus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem persamaan Fisher: nominal = riil + inflasi secara gabungan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh obligasi berkupon ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa waktu tiap arus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa waktu tiap arus secara tepat dalam rangkaian durasi Macaulay. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa waktu tiap arus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa waktu tiap arus dalam durasi Macaulay</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; dimensi hitung terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa waktu tiap arus sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — memeriksa waktu tiap arus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam durasi Macaulay. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa waktu tiap arus diringkas oleh pakem cabang berikut: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa waktu tiap arus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa waktu tiap arus dari awal sampai akhir: rumusan soal, penerapan pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus pada memeriksa waktu tiap arus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa waktu tiap arus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa waktu tiap arus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam durasi Macaulay. Ruang subbab sebelumnya ("Contoh obligasi berkupon") dan subbab berikutnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh obligasi berkupon" sebagai bekal masuk; tanpa bekal itu, memeriksa waktu tiap arus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan kepekaan harga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa waktu tiap arus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan kepekaan harga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan kepekaan harga secara tepat dalam rangkaian durasi Macaulay. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan kepekaan harga tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan kepekaan harga dalam durasi Macaulay</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); kerangka kerja terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan kepekaan harga dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan kepekaan harga — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di durasi Macaulay, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan kepekaan harga bertumpu pada pakem cabang ini: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan kepekaan harga dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi durasi Macaulay diambil kasus yang memuat menyimpulkan kepekaan harga, lalu menyimpulkan kepekaan harga dikerjakan mengikuti pakem persamaan Fisher: nominal = riil + inflasi secara gabungan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan kepekaan harga dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan kepekaan harga harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam durasi Macaulay. Ruang subbab sebelumnya ("Memeriksa waktu tiap arus") dan subbab berikutnya ("Memeriksa arus obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa waktu tiap arus" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kepekaan harga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa arus obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan durasi Macaulay dengan pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa arus obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa arus obligasi secara tepat dalam rangkaian durasi Macaulay. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa arus obligasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa arus obligasi dalam durasi Macaulay</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; dimensi hitung terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa arus obligasi sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — memeriksa arus obligasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di durasi Macaulay, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa arus obligasi diringkas oleh pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa arus obligasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa arus obligasi dari awal sampai akhir: rumusan soal, penerapan pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask pada memeriksa arus obligasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa arus obligasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa arus obligasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam durasi Macaulay. Ruang subbab sebelumnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan kepekaan harga" sebagai bekal masuk; tanpa bekal itu, memeriksa arus obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal durasi Macaulay untuk dipakai pada bab berikutnya, "Durasi termodifikasi". Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa arus obligasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa arus obligasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam durasi Macaulay. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Durasi termodifikasi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui hubungan dengan durasi Macaulay; Contoh obligasi berkupon; Memeriksa waktu tiap arus; Menyimpulkan kepekaan harga. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan durasi termodifikasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Hubungan dengan durasi Macaulay</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan dengan durasi Macaulay secara tepat dalam rangkaian durasi termodifikasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai hubungan dengan durasi Macaulay — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok hubungan dengan durasi Macaulay dalam durasi termodifikasi</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dimensi hitung terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: hubungan dengan durasi Macaulay dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — hubungan dengan durasi Macaulay — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam durasi termodifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada hubungan dengan durasi Macaulay bertumpu pada pakem cabang ini: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal hubungan dengan durasi Macaulay dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi durasi termodifikasi diambil kasus yang memuat hubungan dengan durasi Macaulay, lalu hubungan dengan durasi Macaulay dikerjakan mengikuti pakem amortisasi efektif bunga menurun lawan sliding pokok tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data hubungan dengan durasi Macaulay dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga hubungan dengan durasi Macaulay harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini durasi termodifikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh obligasi berkupon") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, hubungan dengan durasi Macaulay meletakkan bekal bagi seluruh rangkaian durasi termodifikasi. Ke depan, hasilnya diteruskan ke "Contoh obligasi berkupon", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan durasi termodifikasi dengan pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh obligasi berkupon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh obligasi berkupon secara tepat dalam rangkaian durasi termodifikasi. Pada akhir subbab, pembaca sanggup membedakan contoh obligasi berkupon dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam durasi termodifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh obligasi berkupon dalam durasi termodifikasi</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; kerangka kerja terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh obligasi berkupon dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (contoh obligasi berkupon) diurai lebih dulu, sebab kekeliruan pada durasi termodifikasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh obligasi berkupon bertumpu pada pakem cabang ini: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh obligasi berkupon dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi durasi termodifikasi diambil kasus yang memuat contoh obligasi berkupon, lalu contoh obligasi berkupon dikerjakan mengikuti pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh obligasi berkupon dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh obligasi berkupon harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini durasi termodifikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Hubungan dengan durasi Macaulay") dan subbab berikutnya ("Memeriksa waktu tiap arus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan dengan durasi Macaulay" sebagai bekal masuk; tanpa bekal itu, contoh obligasi berkupon kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa waktu tiap arus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan durasi termodifikasi dengan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh obligasi berkupon, kekeliruan khas pembaca adalah tertukar antara contoh obligasi berkupon dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa waktu tiap arus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa waktu tiap arus secara tepat dalam rangkaian durasi termodifikasi. Pada akhir subbab, pembaca sanggup membedakan memeriksa waktu tiap arus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam durasi termodifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa waktu tiap arus dalam durasi termodifikasi</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; dimensi hitung terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa waktu tiap arus dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — memeriksa waktu tiap arus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di durasi termodifikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa waktu tiap arus bertumpu pada pakem cabang ini: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa waktu tiap arus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi durasi termodifikasi diambil kasus yang memuat memeriksa waktu tiap arus, lalu memeriksa waktu tiap arus dikerjakan mengikuti pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa waktu tiap arus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa waktu tiap arus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini durasi termodifikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh obligasi berkupon") dan subbab berikutnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh obligasi berkupon" sebagai bekal masuk; tanpa bekal itu, memeriksa waktu tiap arus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan kepekaan harga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan durasi termodifikasi dengan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan kepekaan harga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan kepekaan harga secara tepat dalam rangkaian durasi termodifikasi. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan kepekaan harga dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam durasi termodifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan kepekaan harga dalam durasi termodifikasi</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; kerangka kerja terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan kepekaan harga dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan kepekaan harga — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di durasi termodifikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan kepekaan harga bertumpu pada pakem cabang ini: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan kepekaan harga dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi durasi termodifikasi diambil kasus yang memuat menyimpulkan kepekaan harga, lalu menyimpulkan kepekaan harga dikerjakan mengikuti pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan kepekaan harga dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan kepekaan harga harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam durasi termodifikasi. Ruang subbab sebelumnya ("Memeriksa waktu tiap arus") dan subbab berikutnya ("Mencatat durasi obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa waktu tiap arus" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kepekaan harga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat durasi obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan durasi termodifikasi dengan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat durasi obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat durasi obligasi secara tepat dalam rangkaian durasi termodifikasi. Pada akhir subbab, pembaca sanggup membedakan mencatat durasi obligasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam durasi termodifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat durasi obligasi dalam durasi termodifikasi</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; dimensi hitung terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat durasi obligasi sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — mencatat durasi obligasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam durasi termodifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat durasi obligasi diringkas oleh pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat durasi obligasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat durasi obligasi dari awal sampai akhir: rumusan soal, penerapan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) pada mencatat durasi obligasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat durasi obligasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat durasi obligasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam durasi termodifikasi. Ruang subbab sebelumnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan kepekaan harga" sebagai bekal masuk; tanpa bekal itu, mencatat durasi obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal durasi termodifikasi untuk dipakai pada bab berikutnya, "Durasi portofolio". Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat durasi obligasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat durasi obligasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam durasi termodifikasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Durasi portofolio</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui rata-rata berbobot; Contoh obligasi berkupon; Memeriksa waktu tiap arus; Menyimpulkan kepekaan harga. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan durasi portofolio sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Rata-rata berbobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rata-rata berbobot secara tepat dalam rangkaian durasi portofolio. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai rata-rata berbobot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok rata-rata berbobot dalam durasi portofolio</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; dimensi hitung terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rata-rata berbobot sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — rata-rata berbobot — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di durasi portofolio, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rata-rata berbobot diringkas oleh pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rata-rata berbobot pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rata-rata berbobot dari awal sampai akhir: rumusan soal, penerapan pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask pada rata-rata berbobot, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rata-rata berbobot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rata-rata berbobot dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini durasi portofolio dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh obligasi berkupon") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, rata-rata berbobot meletakkan bekal bagi seluruh rangkaian durasi portofolio. Ke depan, hasilnya diteruskan ke "Contoh obligasi berkupon", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rata-rata berbobot sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada rata-rata berbobot rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam durasi portofolio. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Contoh obligasi berkupon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh obligasi berkupon secara tepat dalam rangkaian durasi portofolio. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh obligasi berkupon dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh obligasi berkupon dalam durasi portofolio</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; kerangka kerja terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh obligasi berkupon sebagaimana dirumuskan pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Istilah penyusunnya — contoh obligasi berkupon — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam durasi portofolio. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh obligasi berkupon diringkas oleh pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh obligasi berkupon pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh obligasi berkupon dari awal sampai akhir: rumusan soal, penerapan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i pada contoh obligasi berkupon, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh obligasi berkupon yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh obligasi berkupon dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam durasi portofolio. Ruang subbab sebelumnya ("Rata-rata berbobot") dan subbab berikutnya ("Memeriksa waktu tiap arus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Rata-rata berbobot" sebagai bekal masuk; tanpa bekal itu, contoh obligasi berkupon kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa waktu tiap arus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh obligasi berkupon sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa waktu tiap arus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa waktu tiap arus secara tepat dalam rangkaian durasi portofolio. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa waktu tiap arus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa waktu tiap arus dalam durasi portofolio</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; dimensi hitung terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa waktu tiap arus, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — memeriksa waktu tiap arus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam durasi portofolio. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa waktu tiap arus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa waktu tiap arus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang durasi portofolio yang memuat memeriksa waktu tiap arus: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i diterapkan pada memeriksa waktu tiap arus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa waktu tiap arus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa waktu tiap arus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam durasi portofolio. Ruang subbab sebelumnya ("Contoh obligasi berkupon") dan subbab berikutnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh obligasi berkupon" sebagai bekal masuk; tanpa bekal itu, memeriksa waktu tiap arus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan kepekaan harga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan kepekaan harga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan kepekaan harga secara tepat dalam rangkaian durasi portofolio. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan kepekaan harga dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam durasi portofolio.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan kepekaan harga dalam durasi portofolio</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; kerangka kerja terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan kepekaan harga sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — menyimpulkan kepekaan harga — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam durasi portofolio. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan kepekaan harga diringkas oleh pakem cabang berikut: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan kepekaan harga pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan kepekaan harga dari awal sampai akhir: rumusan soal, penerapan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi pada menyimpulkan kepekaan harga, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan kepekaan harga yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan kepekaan harga dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam durasi portofolio. Ruang subbab sebelumnya ("Memeriksa waktu tiap arus") dan subbab berikutnya ("Latihan menghitung durasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa waktu tiap arus" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kepekaan harga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung durasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan kepekaan harga sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyimpulkan kepekaan harga rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam durasi portofolio. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung durasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung durasi secara tepat dalam rangkaian durasi portofolio. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menghitung durasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung durasi dalam durasi portofolio</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dimensi hitung terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menghitung durasi sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — latihan menghitung durasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam durasi portofolio. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menghitung durasi diringkas oleh pakem cabang berikut: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menghitung durasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menghitung durasi dari awal sampai akhir: rumusan soal, penerapan pakem amortisasi efektif bunga menurun lawan sliding pokok tetap pada latihan menghitung durasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menghitung durasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menghitung durasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam durasi portofolio. Ruang subbab sebelumnya ("Menyimpulkan kepekaan harga") dan subbab berikutnya ("Memeriksa arus obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan kepekaan harga" sebagai bekal masuk; tanpa bekal itu, latihan menghitung durasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa arus obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menghitung durasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menghitung durasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam durasi portofolio. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa arus obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa arus obligasi secara tepat dalam rangkaian durasi portofolio. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa arus obligasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa arus obligasi dalam durasi portofolio</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; kerangka kerja terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa arus obligasi, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — memeriksa arus obligasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di durasi portofolio, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa arus obligasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa arus obligasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang durasi portofolio yang memuat memeriksa arus obligasi: diketahui dan ditanyakan ditulis lebih dulu, pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) diterapkan pada memeriksa arus obligasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa arus obligasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa arus obligasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam durasi portofolio. Ruang subbab sebelumnya ("Latihan menghitung durasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menghitung durasi" sebagai bekal masuk; tanpa bekal itu, memeriksa arus obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal durasi portofolio untuk dipakai pada bab berikutnya, "Durasi dan perubahan harga". Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa arus obligasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Durasi dan perubahan harga</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui pendekatan linear; Contoh obligasi berkupon; Memeriksa waktu tiap arus; Menyimpulkan kepekaan harga. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan durasi dan perubahan harga sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pendekatan linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pendekatan linear secara tepat dalam rangkaian durasi dan perubahan harga. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pendekatan linear — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pendekatan linear dalam durasi dan perubahan harga</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dimensi hitung terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pendekatan linear sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (pendekatan linear) diurai lebih dulu, sebab kekeliruan pada durasi dan perubahan harga umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pendekatan linear diringkas oleh pakem cabang berikut: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pendekatan linear pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pendekatan linear dari awal sampai akhir: rumusan soal, penerapan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi pada pendekatan linear, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pendekatan linear yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pendekatan linear dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam durasi dan perubahan harga. Ruang subbab berikutnya ("Contoh obligasi berkupon") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pendekatan linear meletakkan bekal bagi seluruh rangkaian durasi dan perubahan harga. Ke depan, hasilnya diteruskan ke "Contoh obligasi berkupon", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pendekatan linear sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pendekatan linear rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam durasi dan perubahan harga. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Contoh obligasi berkupon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh obligasi berkupon secara tepat dalam rangkaian durasi dan perubahan harga. Pada akhir subbab, pembaca sanggup membedakan contoh obligasi berkupon dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam durasi dan perubahan harga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh obligasi berkupon dalam durasi dan perubahan harga</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; kerangka kerja terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh obligasi berkupon dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (contoh obligasi berkupon) diurai lebih dulu, sebab kekeliruan pada durasi dan perubahan harga umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh obligasi berkupon bertumpu pada pakem cabang ini: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh obligasi berkupon dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi durasi dan perubahan harga diambil kasus yang memuat contoh obligasi berkupon, lalu contoh obligasi berkupon dikerjakan mengikuti pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh obligasi berkupon dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh obligasi berkupon harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam durasi dan perubahan harga. Ruang subbab sebelumnya ("Pendekatan linear") dan subbab berikutnya ("Memeriksa waktu tiap arus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pendekatan linear" sebagai bekal masuk; tanpa bekal itu, contoh obligasi berkupon kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa waktu tiap arus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan durasi dan perubahan harga dengan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh obligasi berkupon, kekeliruan khas pembaca adalah tertukar antara contoh obligasi berkupon dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa waktu tiap arus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa waktu tiap arus secara tepat dalam rangkaian durasi dan perubahan harga. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa waktu tiap arus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa waktu tiap arus dalam durasi dan perubahan harga</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; dimensi hitung terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa waktu tiap arus dipahami mengikuti pakem cabang Matematika Keuangan — NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Istilah penyusunnya — memeriksa waktu tiap arus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam durasi dan perubahan harga. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa waktu tiap arus bertumpu pada pakem cabang ini: durasi Macaulay dan convexity, imunisasi Redington. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa waktu tiap arus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi durasi dan perubahan harga diambil kasus yang memuat memeriksa waktu tiap arus, lalu memeriksa waktu tiap arus dikerjakan mengikuti pakem amortisasi efektif bunga menurun lawan sliding pokok tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa waktu tiap arus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa waktu tiap arus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini durasi dan perubahan harga dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh obligasi berkupon") dan subbab berikutnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh obligasi berkupon" sebagai bekal masuk; tanpa bekal itu, memeriksa waktu tiap arus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan kepekaan harga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan durasi dan perubahan harga dengan pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan kepekaan harga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan kepekaan harga secara tepat dalam rangkaian durasi dan perubahan harga. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan kepekaan harga dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan kepekaan harga dalam durasi dan perubahan harga</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; kerangka kerja terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan kepekaan harga dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan kepekaan harga — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di durasi dan perubahan harga, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan kepekaan harga bertumpu pada pakem cabang ini: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan kepekaan harga dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi durasi dan perubahan harga diambil kasus yang memuat menyimpulkan kepekaan harga, lalu menyimpulkan kepekaan harga dikerjakan mengikuti pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan kepekaan harga dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan kepekaan harga harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam durasi dan perubahan harga. Ruang subbab sebelumnya ("Memeriksa waktu tiap arus") dan subbab berikutnya ("Memeriksa arus obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa waktu tiap arus" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kepekaan harga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa arus obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan durasi dan perubahan harga dengan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan kepekaan harga, kekeliruan khas pembaca adalah tertukar antara menyimpulkan kepekaan harga dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa arus obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa arus obligasi secara tepat dalam rangkaian durasi dan perubahan harga. Pada akhir subbab, pembaca sanggup membedakan memeriksa arus obligasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam durasi dan perubahan harga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa arus obligasi dalam durasi dan perubahan harga</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; dimensi hitung terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa arus obligasi sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — memeriksa arus obligasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam durasi dan perubahan harga. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa arus obligasi diringkas oleh pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa arus obligasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa arus obligasi dari awal sampai akhir: rumusan soal, penerapan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i pada memeriksa arus obligasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa arus obligasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa arus obligasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam durasi dan perubahan harga. Ruang subbab sebelumnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan kepekaan harga" sebagai bekal masuk; tanpa bekal itu, memeriksa arus obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal durasi dan perubahan harga untuk dipakai pada bab berikutnya, "Gagasan convexity". Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa arus obligasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa arus obligasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam durasi dan perubahan harga. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Gagasan convexity</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui kelengkungan hubungan harga dan tingkat; Contoh obligasi berkupon; Memeriksa waktu tiap arus; Menyimpulkan kepekaan harga. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gagasan convexity sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kelengkungan hubungan harga dan tingkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kelengkungan hubungan harga dan tingkat secara tepat dalam rangkaian gagasan convexity. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kelengkungan hubungan harga — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kelengkungan hubungan harga dalam gagasan convexity</li>
    <li>Pokok tingkat pada subbab ini</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; dimensi hitung terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kelengkungan hubungan harga dan tingkat dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — kelengkungan hubungan harga; tingkat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan convexity. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kelengkungan hubungan harga dan tingkat bertumpu pada pakem cabang ini: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kelengkungan hubungan harga dan tingkat dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan convexity diambil kasus yang memuat kelengkungan hubungan harga, lalu kelengkungan hubungan harga dan tingkat dikerjakan mengikuti pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kelengkungan hubungan harga dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kelengkungan hubungan harga dan tingkat harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan convexity dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh obligasi berkupon") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kelengkungan hubungan harga dan tingkat meletakkan bekal bagi seluruh rangkaian gagasan convexity. Ke depan, hasilnya diteruskan ke "Contoh obligasi berkupon", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan gagasan convexity dengan pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kelengkungan hubungan harga dan tingkat, kekeliruan khas pembaca adalah tertukar antara kelengkungan hubungan harga dan tingkat, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Contoh obligasi berkupon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh obligasi berkupon secara tepat dalam rangkaian gagasan convexity. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh obligasi berkupon — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh obligasi berkupon dalam gagasan convexity</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; kerangka kerja terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh obligasi berkupon, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Unsur istilah yang menyusunnya (contoh obligasi berkupon) diurai lebih dulu, sebab kekeliruan pada gagasan convexity umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh obligasi berkupon.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh obligasi berkupon, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan convexity yang memuat contoh obligasi berkupon: diketahui dan ditanyakan ditulis lebih dulu, pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik diterapkan pada contoh obligasi berkupon baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh obligasi berkupon diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh obligasi berkupon, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan convexity. Ruang subbab sebelumnya ("Kelengkungan hubungan harga dan tingkat") dan subbab berikutnya ("Memeriksa waktu tiap arus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kelengkungan hubungan harga dan tingkat" sebagai bekal masuk; tanpa bekal itu, contoh obligasi berkupon kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa waktu tiap arus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa waktu tiap arus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa waktu tiap arus secara tepat dalam rangkaian gagasan convexity. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa waktu tiap arus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa waktu tiap arus dalam gagasan convexity</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; dimensi hitung terkait: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa waktu tiap arus, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — memeriksa waktu tiap arus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gagasan convexity, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa waktu tiap arus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa waktu tiap arus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan convexity yang memuat memeriksa waktu tiap arus: diketahui dan ditanyakan ditulis lebih dulu, pakem amortisasi efektif bunga menurun lawan sliding pokok tetap diterapkan pada memeriksa waktu tiap arus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa waktu tiap arus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa waktu tiap arus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan convexity. Ruang subbab sebelumnya ("Contoh obligasi berkupon") dan subbab berikutnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh obligasi berkupon" sebagai bekal masuk; tanpa bekal itu, memeriksa waktu tiap arus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan kepekaan harga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan kepekaan harga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan kepekaan harga secara tepat dalam rangkaian gagasan convexity. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan kepekaan harga — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan kepekaan harga dalam gagasan convexity</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; kerangka kerja terkait: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan kepekaan harga, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (menyimpulkan kepekaan harga) diurai lebih dulu, sebab kekeliruan pada gagasan convexity umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan kepekaan harga.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan kepekaan harga, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan convexity yang memuat menyimpulkan kepekaan harga: diketahui dan ditanyakan ditulis lebih dulu, pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi diterapkan pada menyimpulkan kepekaan harga baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan kepekaan harga diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan kepekaan harga, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan convexity dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa waktu tiap arus") dan subbab berikutnya ("Mencatat durasi obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa waktu tiap arus" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kepekaan harga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat durasi obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem amortisasi efektif bunga menurun lawan sliding pokok tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan kepekaan harga ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat durasi obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat durasi obligasi secara tepat dalam rangkaian gagasan convexity. Pada akhir subbab, pembaca sanggup membedakan mencatat durasi obligasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan convexity.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat durasi obligasi dalam gagasan convexity</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dimensi hitung terkait: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat durasi obligasi dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — mencatat durasi obligasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gagasan convexity, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat durasi obligasi bertumpu pada pakem cabang ini: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat durasi obligasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan convexity diambil kasus yang memuat mencatat durasi obligasi, lalu mencatat durasi obligasi dikerjakan mengikuti pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat durasi obligasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat durasi obligasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan convexity. Ruang subbab sebelumnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan kepekaan harga" sebagai bekal masuk; tanpa bekal itu, mencatat durasi obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gagasan convexity untuk dipakai pada bab berikutnya, "Menghitung convexity". Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan gagasan convexity dengan pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat durasi obligasi, kekeliruan khas pembaca adalah tertukar antara mencatat durasi obligasi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Menghitung convexity</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui contoh obligasi berkupon; Memeriksa waktu tiap arus; Menyimpulkan kepekaan harga; Mencatat durasi obligasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan menghitung convexity sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh obligasi berkupon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh obligasi berkupon secara tepat dalam rangkaian menghitung convexity. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh obligasi berkupon — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh obligasi berkupon dalam menghitung convexity</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; dimensi hitung terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh obligasi berkupon dipahami mengikuti pakem cabang Matematika Keuangan — obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Istilah penyusunnya — contoh obligasi berkupon — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menghitung convexity. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh obligasi berkupon bertumpu pada pakem cabang ini: durasi Macaulay dan convexity, imunisasi Redington. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh obligasi berkupon dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menghitung convexity diambil kasus yang memuat contoh obligasi berkupon, lalu contoh obligasi berkupon dikerjakan mengikuti pakem amortisasi efektif bunga menurun lawan sliding pokok tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh obligasi berkupon dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh obligasi berkupon harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menghitung convexity dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa waktu tiap arus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh obligasi berkupon meletakkan bekal bagi seluruh rangkaian menghitung convexity. Ke depan, hasilnya diteruskan ke "Memeriksa waktu tiap arus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan menghitung convexity dengan pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa waktu tiap arus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa waktu tiap arus secara tepat dalam rangkaian menghitung convexity. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa waktu tiap arus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa waktu tiap arus dalam menghitung convexity</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; kerangka kerja terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa waktu tiap arus dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (memeriksa waktu tiap arus) diurai lebih dulu, sebab kekeliruan pada menghitung convexity umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa waktu tiap arus bertumpu pada pakem cabang ini: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa waktu tiap arus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menghitung convexity diambil kasus yang memuat memeriksa waktu tiap arus, lalu memeriksa waktu tiap arus dikerjakan mengikuti pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa waktu tiap arus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa waktu tiap arus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menghitung convexity. Ruang subbab sebelumnya ("Contoh obligasi berkupon") dan subbab berikutnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh obligasi berkupon" sebagai bekal masuk; tanpa bekal itu, memeriksa waktu tiap arus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan kepekaan harga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan menghitung convexity dengan pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan kepekaan harga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan kepekaan harga secara tepat dalam rangkaian menghitung convexity. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan kepekaan harga — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan kepekaan harga dalam menghitung convexity</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; dimensi hitung terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan kepekaan harga sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (menyimpulkan kepekaan harga) diurai lebih dulu, sebab kekeliruan pada menghitung convexity umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan kepekaan harga diringkas oleh pakem cabang berikut: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan kepekaan harga pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan kepekaan harga dari awal sampai akhir: rumusan soal, penerapan pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap pada menyimpulkan kepekaan harga, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan kepekaan harga yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan kepekaan harga dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menghitung convexity dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa waktu tiap arus") dan subbab berikutnya ("Mencatat durasi obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa waktu tiap arus" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kepekaan harga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat durasi obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem persamaan Fisher: nominal = riil + inflasi secara gabungan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan kepekaan harga sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat durasi obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat durasi obligasi secara tepat dalam rangkaian menghitung convexity. Pada akhir subbab, pembaca sanggup membedakan mencatat durasi obligasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menghitung convexity.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat durasi obligasi dalam menghitung convexity</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; kerangka kerja terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat durasi obligasi sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (mencatat durasi obligasi) diurai lebih dulu, sebab kekeliruan pada menghitung convexity umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat durasi obligasi diringkas oleh pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat durasi obligasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat durasi obligasi dari awal sampai akhir: rumusan soal, penerapan pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap pada mencatat durasi obligasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat durasi obligasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat durasi obligasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menghitung convexity dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan kepekaan harga") dan subbab berikutnya ("Latihan menghitung durasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan kepekaan harga" sebagai bekal masuk; tanpa bekal itu, mencatat durasi obligasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung durasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat durasi obligasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat durasi obligasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam menghitung convexity. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung durasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung durasi secara tepat dalam rangkaian menghitung convexity. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menghitung durasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung durasi dalam menghitung convexity</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dimensi hitung terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menghitung durasi, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — latihan menghitung durasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menghitung convexity, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menghitung durasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menghitung durasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menghitung convexity yang memuat latihan menghitung durasi: diketahui dan ditanyakan ditulis lebih dulu, pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask diterapkan pada latihan menghitung durasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menghitung durasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menghitung durasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menghitung convexity. Ruang subbab sebelumnya ("Mencatat durasi obligasi") dan subbab berikutnya ("Memeriksa arus obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat durasi obligasi" sebagai bekal masuk; tanpa bekal itu, latihan menghitung durasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa arus obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menghitung durasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa arus obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa arus obligasi secara tepat dalam rangkaian menghitung convexity. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa arus obligasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa arus obligasi dalam menghitung convexity</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; kerangka kerja terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa arus obligasi sebagaimana dirumuskan pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Unsur istilah yang menyusunnya (memeriksa arus obligasi) diurai lebih dulu, sebab kekeliruan pada menghitung convexity umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa arus obligasi diringkas oleh pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa arus obligasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa arus obligasi dari awal sampai akhir: rumusan soal, penerapan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i pada memeriksa arus obligasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa arus obligasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa arus obligasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menghitung convexity dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menghitung durasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menghitung durasi" sebagai bekal masuk; tanpa bekal itu, memeriksa arus obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal menghitung convexity untuk dipakai pada bab berikutnya, "Pendekatan durasi dan convexity". Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem persamaan Fisher: nominal = riil + inflasi secara gabungan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa arus obligasi sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pendekatan durasi dan convexity</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui contoh obligasi berkupon; Memeriksa waktu tiap arus; Menyimpulkan kepekaan harga; Mencatat durasi obligasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendekatan durasi dan convexity sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh obligasi berkupon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh obligasi berkupon secara tepat dalam rangkaian pendekatan durasi dan convexity. Pada akhir subbab, pembaca sanggup membedakan contoh obligasi berkupon dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendekatan durasi dan convexity.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh obligasi berkupon dalam pendekatan durasi dan convexity</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; dimensi hitung terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh obligasi berkupon sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — contoh obligasi berkupon — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendekatan durasi dan convexity, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh obligasi berkupon diringkas oleh pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh obligasi berkupon pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh obligasi berkupon dari awal sampai akhir: rumusan soal, penerapan pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus pada contoh obligasi berkupon, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh obligasi berkupon yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh obligasi berkupon dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendekatan durasi dan convexity. Ruang subbab berikutnya ("Memeriksa waktu tiap arus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh obligasi berkupon meletakkan bekal bagi seluruh rangkaian pendekatan durasi dan convexity. Ke depan, hasilnya diteruskan ke "Memeriksa waktu tiap arus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh obligasi berkupon sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh obligasi berkupon rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendekatan durasi dan convexity. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa waktu tiap arus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa waktu tiap arus secara tepat dalam rangkaian pendekatan durasi dan convexity. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa waktu tiap arus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa waktu tiap arus dalam pendekatan durasi dan convexity</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; kerangka kerja terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa waktu tiap arus dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — memeriksa waktu tiap arus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendekatan durasi dan convexity, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa waktu tiap arus bertumpu pada pakem cabang ini: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa waktu tiap arus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendekatan durasi dan convexity diambil kasus yang memuat memeriksa waktu tiap arus, lalu memeriksa waktu tiap arus dikerjakan mengikuti pakem persamaan Fisher: nominal = riil + inflasi secara gabungan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa waktu tiap arus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa waktu tiap arus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendekatan durasi dan convexity. Ruang subbab sebelumnya ("Contoh obligasi berkupon") dan subbab berikutnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh obligasi berkupon" sebagai bekal masuk; tanpa bekal itu, memeriksa waktu tiap arus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan kepekaan harga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan pendekatan durasi dan convexity dengan pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan kepekaan harga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan kepekaan harga secara tepat dalam rangkaian pendekatan durasi dan convexity. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan kepekaan harga dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendekatan durasi dan convexity.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan kepekaan harga dalam pendekatan durasi dan convexity</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; dimensi hitung terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan kepekaan harga dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — menyimpulkan kepekaan harga — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendekatan durasi dan convexity. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan kepekaan harga bertumpu pada pakem cabang ini: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan kepekaan harga dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendekatan durasi dan convexity diambil kasus yang memuat menyimpulkan kepekaan harga, lalu menyimpulkan kepekaan harga dikerjakan mengikuti pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan kepekaan harga dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan kepekaan harga harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendekatan durasi dan convexity. Ruang subbab sebelumnya ("Memeriksa waktu tiap arus") dan subbab berikutnya ("Mencatat durasi obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa waktu tiap arus" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kepekaan harga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat durasi obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan pendekatan durasi dan convexity dengan pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat durasi obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat durasi obligasi secara tepat dalam rangkaian pendekatan durasi dan convexity. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat durasi obligasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat durasi obligasi dalam pendekatan durasi dan convexity</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; kerangka kerja terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat durasi obligasi dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — mencatat durasi obligasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendekatan durasi dan convexity. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat durasi obligasi bertumpu pada pakem cabang ini: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat durasi obligasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendekatan durasi dan convexity diambil kasus yang memuat mencatat durasi obligasi, lalu mencatat durasi obligasi dikerjakan mengikuti pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat durasi obligasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat durasi obligasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendekatan durasi dan convexity dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan kepekaan harga") dan subbab berikutnya ("Memeriksa arus obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan kepekaan harga" sebagai bekal masuk; tanpa bekal itu, mencatat durasi obligasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa arus obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan pendekatan durasi dan convexity dengan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat durasi obligasi, kekeliruan khas pembaca adalah tertukar antara mencatat durasi obligasi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa arus obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa arus obligasi secara tepat dalam rangkaian pendekatan durasi dan convexity. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa arus obligasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa arus obligasi dalam pendekatan durasi dan convexity</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dimensi hitung terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa arus obligasi dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — memeriksa arus obligasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendekatan durasi dan convexity, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa arus obligasi bertumpu pada pakem cabang ini: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa arus obligasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendekatan durasi dan convexity diambil kasus yang memuat memeriksa arus obligasi, lalu memeriksa arus obligasi dikerjakan mengikuti pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa arus obligasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa arus obligasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendekatan durasi dan convexity. Ruang subbab sebelumnya ("Mencatat durasi obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat durasi obligasi" sebagai bekal masuk; tanpa bekal itu, memeriksa arus obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendekatan durasi dan convexity untuk dipakai pada bab berikutnya, "Durasi obligasi tanpa kupon". Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan pendekatan durasi dan convexity dengan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa arus obligasi, kekeliruan khas pembaca adalah tertukar antara memeriksa arus obligasi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Durasi obligasi tanpa kupon</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui sama dengan waktunya; Contoh obligasi berkupon; Memeriksa waktu tiap arus; Menyimpulkan kepekaan harga. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan durasi obligasi tanpa kupon sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Sama dengan waktunya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sama dengan waktunya secara tepat dalam rangkaian durasi obligasi tanpa kupon. Pada akhir subbab, pembaca sanggup membedakan sama dengan waktunya dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam durasi obligasi tanpa kupon.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sama dengan waktunya dalam durasi obligasi tanpa kupon</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; dimensi hitung terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sama dengan waktunya sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (sama dengan waktunya) diurai lebih dulu, sebab kekeliruan pada durasi obligasi tanpa kupon umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sama dengan waktunya diringkas oleh pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sama dengan waktunya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sama dengan waktunya dari awal sampai akhir: rumusan soal, penerapan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan pada sama dengan waktunya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sama dengan waktunya yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sama dengan waktunya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam durasi obligasi tanpa kupon. Ruang subbab berikutnya ("Contoh obligasi berkupon") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sama dengan waktunya meletakkan bekal bagi seluruh rangkaian durasi obligasi tanpa kupon. Ke depan, hasilnya diteruskan ke "Contoh obligasi berkupon", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sama dengan waktunya sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sama dengan waktunya rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam durasi obligasi tanpa kupon. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Contoh obligasi berkupon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh obligasi berkupon secara tepat dalam rangkaian durasi obligasi tanpa kupon. Pada akhir subbab, pembaca sanggup membedakan contoh obligasi berkupon dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam durasi obligasi tanpa kupon.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh obligasi berkupon dalam durasi obligasi tanpa kupon</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; kerangka kerja terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh obligasi berkupon sebagaimana dirumuskan pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Unsur istilah yang menyusunnya (contoh obligasi berkupon) diurai lebih dulu, sebab kekeliruan pada durasi obligasi tanpa kupon umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh obligasi berkupon diringkas oleh pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh obligasi berkupon pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh obligasi berkupon dari awal sampai akhir: rumusan soal, penerapan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i pada contoh obligasi berkupon, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh obligasi berkupon yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh obligasi berkupon dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam durasi obligasi tanpa kupon. Ruang subbab sebelumnya ("Sama dengan waktunya") dan subbab berikutnya ("Memeriksa waktu tiap arus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sama dengan waktunya" sebagai bekal masuk; tanpa bekal itu, contoh obligasi berkupon kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa waktu tiap arus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh obligasi berkupon sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa waktu tiap arus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa waktu tiap arus secara tepat dalam rangkaian durasi obligasi tanpa kupon. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa waktu tiap arus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa waktu tiap arus dalam durasi obligasi tanpa kupon</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; dimensi hitung terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa waktu tiap arus sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (memeriksa waktu tiap arus) diurai lebih dulu, sebab kekeliruan pada durasi obligasi tanpa kupon umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa waktu tiap arus diringkas oleh pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa waktu tiap arus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa waktu tiap arus dari awal sampai akhir: rumusan soal, penerapan pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik pada memeriksa waktu tiap arus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa waktu tiap arus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa waktu tiap arus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini durasi obligasi tanpa kupon dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh obligasi berkupon") dan subbab berikutnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh obligasi berkupon" sebagai bekal masuk; tanpa bekal itu, memeriksa waktu tiap arus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan kepekaan harga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem persamaan Fisher: nominal = riil + inflasi secara gabungan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa waktu tiap arus sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa waktu tiap arus rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam durasi obligasi tanpa kupon. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan kepekaan harga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan kepekaan harga secara tepat dalam rangkaian durasi obligasi tanpa kupon. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan kepekaan harga dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan kepekaan harga dalam durasi obligasi tanpa kupon</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; kerangka kerja terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan kepekaan harga dipahami mengikuti pakem cabang Matematika Keuangan — obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Unsur istilah yang menyusunnya (menyimpulkan kepekaan harga) diurai lebih dulu, sebab kekeliruan pada durasi obligasi tanpa kupon umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan kepekaan harga bertumpu pada pakem cabang ini: durasi Macaulay dan convexity, imunisasi Redington. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan kepekaan harga dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi durasi obligasi tanpa kupon diambil kasus yang memuat menyimpulkan kepekaan harga, lalu menyimpulkan kepekaan harga dikerjakan mengikuti pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan kepekaan harga dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan kepekaan harga harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini durasi obligasi tanpa kupon dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa waktu tiap arus") dan subbab berikutnya ("Mencatat durasi obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa waktu tiap arus" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kepekaan harga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat durasi obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan durasi obligasi tanpa kupon dengan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat durasi obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat durasi obligasi secara tepat dalam rangkaian durasi obligasi tanpa kupon. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat durasi obligasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat durasi obligasi dalam durasi obligasi tanpa kupon</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dimensi hitung terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat durasi obligasi, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Unsur istilah yang menyusunnya (mencatat durasi obligasi) diurai lebih dulu, sebab kekeliruan pada durasi obligasi tanpa kupon umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat durasi obligasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat durasi obligasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang durasi obligasi tanpa kupon yang memuat mencatat durasi obligasi: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i diterapkan pada mencatat durasi obligasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat durasi obligasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat durasi obligasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam durasi obligasi tanpa kupon. Ruang subbab sebelumnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan kepekaan harga" sebagai bekal masuk; tanpa bekal itu, mencatat durasi obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal durasi obligasi tanpa kupon untuk dipakai pada bab berikutnya, "Tabel durasi obligasi". Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Tabel durasi obligasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui kolom obligasi; Kolom durasi; Contoh pengisian; Memeriksa waktu tiap arus. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tabel durasi obligasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kolom obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom obligasi secara tepat dalam rangkaian tabel durasi obligasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kolom obligasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom obligasi dalam tabel durasi obligasi</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; dimensi hitung terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kolom obligasi, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (kolom obligasi) diurai lebih dulu, sebab kekeliruan pada tabel durasi obligasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kolom obligasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kolom obligasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel durasi obligasi yang memuat kolom obligasi: diketahui dan ditanyakan ditulis lebih dulu, pakem amortisasi efektif bunga menurun lawan sliding pokok tetap diterapkan pada kolom obligasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kolom obligasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kolom obligasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel durasi obligasi. Ruang subbab berikutnya ("Kolom durasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kolom obligasi meletakkan bekal bagi seluruh rangkaian tabel durasi obligasi. Ke depan, hasilnya diteruskan ke "Kolom durasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kolom obligasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Kolom durasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom durasi secara tepat dalam rangkaian tabel durasi obligasi. Pada akhir subbab, pembaca sanggup membedakan kolom durasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel durasi obligasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom durasi dalam tabel durasi obligasi</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; kerangka kerja terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kolom durasi, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Pembaca dikenalkan pada kosakata pokoknya — kolom durasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel durasi obligasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kolom durasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kolom durasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel durasi obligasi yang memuat kolom durasi: diketahui dan ditanyakan ditulis lebih dulu, pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) diterapkan pada kolom durasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kolom durasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kolom durasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel durasi obligasi. Ruang subbab sebelumnya ("Kolom obligasi") dan subbab berikutnya ("Contoh pengisian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom obligasi" sebagai bekal masuk; tanpa bekal itu, kolom durasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh pengisian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pengisian secara tepat dalam rangkaian tabel durasi obligasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh pengisian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pengisian dalam tabel durasi obligasi</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dimensi hitung terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh pengisian dipahami mengikuti pakem cabang Matematika Keuangan — obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Pembaca dikenalkan pada kosakata pokoknya — contoh pengisian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel durasi obligasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh pengisian bertumpu pada pakem cabang ini: durasi Macaulay dan convexity, imunisasi Redington. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh pengisian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tabel durasi obligasi diambil kasus yang memuat contoh pengisian, lalu contoh pengisian dikerjakan mengikuti pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh pengisian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh pengisian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel durasi obligasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Kolom durasi") dan subbab berikutnya ("Memeriksa waktu tiap arus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom durasi" sebagai bekal masuk; tanpa bekal itu, contoh pengisian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa waktu tiap arus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan tabel durasi obligasi dengan pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa waktu tiap arus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa waktu tiap arus secara tepat dalam rangkaian tabel durasi obligasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa waktu tiap arus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa waktu tiap arus dalam tabel durasi obligasi</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; kerangka kerja terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa waktu tiap arus sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (memeriksa waktu tiap arus) diurai lebih dulu, sebab kekeliruan pada tabel durasi obligasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa waktu tiap arus diringkas oleh pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa waktu tiap arus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa waktu tiap arus dari awal sampai akhir: rumusan soal, penerapan pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik pada memeriksa waktu tiap arus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa waktu tiap arus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa waktu tiap arus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel durasi obligasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh pengisian") dan subbab berikutnya ("Latihan menghitung durasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pengisian" sebagai bekal masuk; tanpa bekal itu, memeriksa waktu tiap arus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung durasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa waktu tiap arus sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa waktu tiap arus rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam tabel durasi obligasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung durasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung durasi secara tepat dalam rangkaian tabel durasi obligasi. Pada akhir subbab, pembaca sanggup membedakan latihan menghitung durasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel durasi obligasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung durasi dalam tabel durasi obligasi</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; dimensi hitung terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menghitung durasi sebagaimana dirumuskan pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Istilah penyusunnya — latihan menghitung durasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tabel durasi obligasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menghitung durasi diringkas oleh pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menghitung durasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menghitung durasi dari awal sampai akhir: rumusan soal, penerapan pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus pada latihan menghitung durasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menghitung durasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menghitung durasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel durasi obligasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa waktu tiap arus") dan subbab berikutnya ("Memeriksa arus obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa waktu tiap arus" sebagai bekal masuk; tanpa bekal itu, latihan menghitung durasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa arus obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menghitung durasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menghitung durasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam tabel durasi obligasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem durasi Macaulay dan convexity, imunisasi Redington, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa arus obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa arus obligasi secara tepat dalam rangkaian tabel durasi obligasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa arus obligasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa arus obligasi dalam tabel durasi obligasi</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); kerangka kerja terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa arus obligasi, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Unsur istilah yang menyusunnya (memeriksa arus obligasi) diurai lebih dulu, sebab kekeliruan pada tabel durasi obligasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa arus obligasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa arus obligasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel durasi obligasi yang memuat memeriksa arus obligasi: diketahui dan ditanyakan ditulis lebih dulu, pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus diterapkan pada memeriksa arus obligasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa arus obligasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa arus obligasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tabel durasi obligasi. Ruang subbab sebelumnya ("Latihan menghitung durasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menghitung durasi" sebagai bekal masuk; tanpa bekal itu, memeriksa arus obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal tabel durasi obligasi untuk dipakai pada bab berikutnya, "Kesalahan umum durasi". Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum durasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui salah satuan tahun; Lupa frekuensi kupon; Mencampur dua jenis durasi; Cara memperbaiki. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kesalahan umum durasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Salah satuan tahun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan salah satuan tahun secara tepat dalam rangkaian kesalahan umum durasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil salah satuan tahun dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah satuan tahun dalam kesalahan umum durasi</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; dimensi hitung terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah salah satuan tahun, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — salah satuan tahun — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum durasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan Fisher: nominal = riil + inflasi secara gabungan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks salah satuan tahun.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada salah satuan tahun, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum durasi yang memuat salah satuan tahun: diketahui dan ditanyakan ditulis lebih dulu, pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask diterapkan pada salah satuan tahun baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada salah satuan tahun diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada salah satuan tahun, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum durasi. Ruang subbab berikutnya ("Lupa frekuensi kupon") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, salah satuan tahun meletakkan bekal bagi seluruh rangkaian kesalahan umum durasi. Ke depan, hasilnya diteruskan ke "Lupa frekuensi kupon", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada salah satuan tahun ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan Fisher: nominal = riil + inflasi secara gabungan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Lupa frekuensi kupon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lupa frekuensi kupon secara tepat dalam rangkaian kesalahan umum durasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai lupa frekuensi kupon — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok lupa frekuensi kupon dalam kesalahan umum durasi</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; kerangka kerja terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lupa frekuensi kupon sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (lupa frekuensi kupon) diurai lebih dulu, sebab kekeliruan pada kesalahan umum durasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lupa frekuensi kupon diringkas oleh pakem cabang berikut: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lupa frekuensi kupon pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lupa frekuensi kupon dari awal sampai akhir: rumusan soal, penerapan pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus pada lupa frekuensi kupon, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lupa frekuensi kupon yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lupa frekuensi kupon dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum durasi. Ruang subbab sebelumnya ("Salah satuan tahun") dan subbab berikutnya ("Mencampur dua jenis durasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah satuan tahun" sebagai bekal masuk; tanpa bekal itu, lupa frekuensi kupon kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencampur dua jenis durasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lupa frekuensi kupon sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Mencampur dua jenis durasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencampur dua jenis durasi secara tepat dalam rangkaian kesalahan umum durasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencampur dua jenis durasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencampur dua jenis durasi dalam kesalahan umum durasi</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; dimensi hitung terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencampur dua jenis durasi, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — mencampur dua jenis durasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum durasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencampur dua jenis durasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencampur dua jenis durasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum durasi yang memuat mencampur dua jenis durasi: diketahui dan ditanyakan ditulis lebih dulu, pakem amortisasi efektif bunga menurun lawan sliding pokok tetap diterapkan pada mencampur dua jenis durasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencampur dua jenis durasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencampur dua jenis durasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum durasi. Ruang subbab sebelumnya ("Lupa frekuensi kupon") dan subbab berikutnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Lupa frekuensi kupon" sebagai bekal masuk; tanpa bekal itu, mencampur dua jenis durasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Cara memperbaiki", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mencampur dua jenis durasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara memperbaiki secara tepat dalam rangkaian kesalahan umum durasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cara memperbaiki dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok cara memperbaiki dalam kesalahan umum durasi</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; kerangka kerja terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cara memperbaiki, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (cara memperbaiki) diurai lebih dulu, sebab kekeliruan pada kesalahan umum durasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: amortisasi efektif bunga menurun lawan sliding pokok tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cara memperbaiki.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cara memperbaiki, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum durasi yang memuat cara memperbaiki: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i diterapkan pada cara memperbaiki baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cara memperbaiki diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cara memperbaiki, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum durasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencampur dua jenis durasi") dan subbab berikutnya ("Memeriksa arus obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencampur dua jenis durasi" sebagai bekal masuk; tanpa bekal itu, cara memperbaiki kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa arus obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa arus obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa arus obligasi secara tepat dalam rangkaian kesalahan umum durasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa arus obligasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa arus obligasi dalam kesalahan umum durasi</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dimensi hitung terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa arus obligasi sebagaimana dirumuskan pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Pembaca dikenalkan pada kosakata pokoknya — memeriksa arus obligasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum durasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa arus obligasi diringkas oleh pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa arus obligasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa arus obligasi dari awal sampai akhir: rumusan soal, penerapan pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel pada memeriksa arus obligasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa arus obligasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa arus obligasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum durasi. Ruang subbab sebelumnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Cara memperbaiki" sebagai bekal masuk; tanpa bekal itu, memeriksa arus obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kesalahan umum durasi untuk dipakai pada bab berikutnya, "Latihan durasi Macaulay". Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa arus obligasi sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan durasi Macaulay</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui soal sederhana; Soal pembanding; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan durasi Macaulay sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal sederhana secara tepat dalam rangkaian latihan durasi Macaulay. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal sederhana dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal sederhana dalam latihan durasi Macaulay</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; dimensi hitung terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal sederhana dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — soal sederhana — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan durasi Macaulay, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal sederhana bertumpu pada pakem cabang ini: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal sederhana dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan durasi Macaulay diambil kasus yang memuat soal sederhana, lalu soal sederhana dikerjakan mengikuti pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal sederhana dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal sederhana harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan durasi Macaulay. Ruang subbab berikutnya ("Soal pembanding") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal sederhana meletakkan bekal bagi seluruh rangkaian latihan durasi Macaulay. Ke depan, hasilnya diteruskan ke "Soal pembanding", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan latihan durasi Macaulay dengan pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada soal sederhana, kekeliruan khas pembaca adalah tertukar antara soal sederhana dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Soal pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal pembanding secara tepat dalam rangkaian latihan durasi Macaulay. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok soal pembanding tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal pembanding dalam latihan durasi Macaulay</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; kerangka kerja terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal pembanding, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — soal pembanding — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan durasi Macaulay, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal pembanding.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal pembanding, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan durasi Macaulay yang memuat soal pembanding: diketahui dan ditanyakan ditulis lebih dulu, pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus diterapkan pada soal pembanding baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal pembanding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal pembanding, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan durasi Macaulay dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal sederhana") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal sederhana" sebagai bekal masuk; tanpa bekal itu, soal pembanding kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan durasi Macaulay. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok soal campuran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan durasi Macaulay</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dimensi hitung terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal campuran dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — soal campuran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan durasi Macaulay, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal campuran bertumpu pada pakem cabang ini: persamaan Fisher: nominal = riil + inflasi secara gabungan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal campuran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan durasi Macaulay diambil kasus yang memuat soal campuran, lalu soal campuran dikerjakan mengikuti pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal campuran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal campuran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan durasi Macaulay. Ruang subbab sebelumnya ("Soal pembanding") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal pembanding" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan latihan durasi Macaulay dengan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada soal campuran, kekeliruan khas pembaca adalah tertukar antara soal campuran dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan durasi Macaulay. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pembahasan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan durasi Macaulay</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; kerangka kerja terkait: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pembahasan, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — pembahasan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan durasi Macaulay. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pembahasan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pembahasan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan durasi Macaulay yang memuat pembahasan: diketahui dan ditanyakan ditulis lebih dulu, pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) diterapkan pada pembahasan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pembahasan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pembahasan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan durasi Macaulay dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Mencatat durasi obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat durasi obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat durasi obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat durasi obligasi secara tepat dalam rangkaian latihan durasi Macaulay. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat durasi obligasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat durasi obligasi dalam latihan durasi Macaulay</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; dimensi hitung terkait: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat durasi obligasi dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (mencatat durasi obligasi) diurai lebih dulu, sebab kekeliruan pada latihan durasi Macaulay umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat durasi obligasi bertumpu pada pakem cabang ini: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat durasi obligasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan durasi Macaulay diambil kasus yang memuat mencatat durasi obligasi, lalu mencatat durasi obligasi dikerjakan mengikuti pakem amortisasi efektif bunga menurun lawan sliding pokok tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat durasi obligasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat durasi obligasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan durasi Macaulay. Ruang subbab sebelumnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, mencatat durasi obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan durasi Macaulay untuk dipakai pada bab berikutnya, "Latihan durasi termodifikasi". Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan latihan durasi Macaulay dengan pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat durasi obligasi, kekeliruan khas pembaca adalah tertukar antara mencatat durasi obligasi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan durasi termodifikasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui soal sederhana; Soal pembanding; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan durasi termodifikasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal sederhana secara tepat dalam rangkaian latihan durasi termodifikasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok soal sederhana tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal sederhana dalam latihan durasi termodifikasi</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dimensi hitung terkait: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti soal sederhana sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — soal sederhana — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan durasi termodifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur soal sederhana diringkas oleh pakem cabang berikut: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi soal sederhana pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus soal sederhana dari awal sampai akhir: rumusan soal, penerapan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i pada soal sederhana, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data soal sederhana yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang soal sederhana dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan durasi termodifikasi. Ruang subbab berikutnya ("Soal pembanding") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal sederhana meletakkan bekal bagi seluruh rangkaian latihan durasi termodifikasi. Ke depan, hasilnya diteruskan ke "Soal pembanding", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem persamaan Fisher: nominal = riil + inflasi secara gabungan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil soal sederhana sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada soal sederhana rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan durasi termodifikasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Soal pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal pembanding secara tepat dalam rangkaian latihan durasi termodifikasi. Pada akhir subbab, pembaca sanggup membedakan soal pembanding dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan durasi termodifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal pembanding dalam latihan durasi termodifikasi</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; kerangka kerja terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal pembanding, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — soal pembanding — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan durasi termodifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal pembanding.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal pembanding, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan durasi termodifikasi yang memuat soal pembanding: diketahui dan ditanyakan ditulis lebih dulu, pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap diterapkan pada soal pembanding baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal pembanding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal pembanding, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan durasi termodifikasi. Ruang subbab sebelumnya ("Soal sederhana") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal sederhana" sebagai bekal masuk; tanpa bekal itu, soal pembanding kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada soal pembanding ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan durasi termodifikasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok soal campuran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan durasi termodifikasi</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dimensi hitung terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal campuran, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — soal campuran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan durasi termodifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal campuran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal campuran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan durasi termodifikasi yang memuat soal campuran: diketahui dan ditanyakan ditulis lebih dulu, pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik diterapkan pada soal campuran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal campuran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal campuran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan durasi termodifikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal pembanding") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal pembanding" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada soal campuran ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan durasi termodifikasi. Pada akhir subbab, pembaca sanggup membedakan pembahasan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan durasi termodifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan durasi termodifikasi</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; kerangka kerja terkait: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pembahasan dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — pembahasan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan durasi termodifikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pembahasan bertumpu pada pakem cabang ini: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pembahasan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan durasi termodifikasi diambil kasus yang memuat pembahasan, lalu pembahasan dikerjakan mengikuti pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pembahasan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pembahasan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan durasi termodifikasi. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Latihan menghitung durasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung durasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan latihan durasi termodifikasi dengan pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pembahasan, kekeliruan khas pembaca adalah tertukar antara pembahasan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung durasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung durasi secara tepat dalam rangkaian latihan durasi termodifikasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menghitung durasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung durasi dalam latihan durasi termodifikasi</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; dimensi hitung terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menghitung durasi, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — latihan menghitung durasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan durasi termodifikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menghitung durasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menghitung durasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan durasi termodifikasi yang memuat latihan menghitung durasi: diketahui dan ditanyakan ditulis lebih dulu, pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel diterapkan pada latihan menghitung durasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menghitung durasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menghitung durasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan durasi termodifikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pembahasan") dan subbab berikutnya ("Memeriksa arus obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, latihan menghitung durasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa arus obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem amortisasi efektif bunga menurun lawan sliding pokok tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menghitung durasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa arus obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa arus obligasi secara tepat dalam rangkaian latihan durasi termodifikasi. Pada akhir subbab, pembaca sanggup membedakan memeriksa arus obligasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan durasi termodifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa arus obligasi dalam latihan durasi termodifikasi</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; kerangka kerja terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa arus obligasi dipahami mengikuti pakem cabang Matematika Keuangan — obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Pembaca dikenalkan pada kosakata pokoknya — memeriksa arus obligasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan durasi termodifikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa arus obligasi bertumpu pada pakem cabang ini: durasi Macaulay dan convexity, imunisasi Redington. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa arus obligasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan durasi termodifikasi diambil kasus yang memuat memeriksa arus obligasi, lalu memeriksa arus obligasi dikerjakan mengikuti pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa arus obligasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa arus obligasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan durasi termodifikasi. Ruang subbab sebelumnya ("Latihan menghitung durasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menghitung durasi" sebagai bekal masuk; tanpa bekal itu, memeriksa arus obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan durasi termodifikasi untuk dipakai pada bab berikutnya, "Soal cerita menilai kepekaan harga". Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan latihan durasi termodifikasi dengan pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita menilai kepekaan harga</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui membaca data; Menghitung; Menyimpulkan kepekaan harga; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan soal cerita menilai kepekaan harga sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca data secara tepat dalam rangkaian soal cerita menilai kepekaan harga. Pada akhir subbab, pembaca sanggup membedakan membaca data dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita menilai kepekaan harga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data dalam soal cerita menilai kepekaan harga</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; dimensi hitung terkait: amortisasi efektif bunga menurun lawan sliding pokok tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membaca data sebagaimana dirumuskan pakem cabang Matematika Keuangan: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Istilah penyusunnya — membaca data — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita menilai kepekaan harga. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membaca data diringkas oleh pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi membaca data pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus membaca data dari awal sampai akhir: rumusan soal, penerapan pakem amortisasi efektif bunga menurun lawan sliding pokok tetap pada membaca data, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data membaca data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang membaca data dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita menilai kepekaan harga. Ruang subbab berikutnya ("Menghitung") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca data meletakkan bekal bagi seluruh rangkaian soal cerita menilai kepekaan harga. Ke depan, hasilnya diteruskan ke "Menghitung", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membaca data sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada membaca data rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam soal cerita menilai kepekaan harga. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung secara tepat dalam rangkaian soal cerita menilai kepekaan harga. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menghitung dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghitung dalam soal cerita menilai kepekaan harga</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; kerangka kerja terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menghitung, dibaca persis dalam pakem cabang Matematika Keuangan: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Istilah penyusunnya — menghitung — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita menilai kepekaan harga. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menghitung.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menghitung, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita menilai kepekaan harga yang memuat menghitung: diketahui dan ditanyakan ditulis lebih dulu, pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap diterapkan pada menghitung baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menghitung diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menghitung, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita menilai kepekaan harga. Ruang subbab sebelumnya ("Membaca data") dan subbab berikutnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca data" sebagai bekal masuk; tanpa bekal itu, menghitung kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan kepekaan harga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem persamaan Fisher: nominal = riil + inflasi secara gabungan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menghitung ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan kepekaan harga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan kepekaan harga secara tepat dalam rangkaian soal cerita menilai kepekaan harga. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan kepekaan harga dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan kepekaan harga dalam soal cerita menilai kepekaan harga</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; dimensi hitung terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan kepekaan harga sebagaimana dirumuskan pakem cabang Matematika Keuangan: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus. Istilah penyusunnya — menyimpulkan kepekaan harga — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita menilai kepekaan harga. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan kepekaan harga diringkas oleh pakem cabang berikut: persamaan Fisher: nominal = riil + inflasi secara gabungan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan kepekaan harga pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan kepekaan harga dari awal sampai akhir: rumusan soal, penerapan pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap pada menyimpulkan kepekaan harga, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan kepekaan harga yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan kepekaan harga dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini soal cerita menilai kepekaan harga dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menghitung") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menghitung" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kepekaan harga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan kepekaan harga sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyimpulkan kepekaan harga rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam soal cerita menilai kepekaan harga. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian soal cerita menilai kepekaan harga. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam soal cerita menilai kepekaan harga</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; kerangka kerja terkait: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa sebagaimana dirumuskan pakem cabang Matematika Keuangan: persamaan Fisher: nominal = riil + inflasi secara gabungan. Istilah penyusunnya — memeriksa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita menilai kepekaan harga. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa diringkas oleh pakem cabang berikut: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa dari awal sampai akhir: rumusan soal, penerapan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) pada memeriksa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini soal cerita menilai kepekaan harga dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan kepekaan harga") dan subbab berikutnya ("Memeriksa arus obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan kepekaan harga" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa arus obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam soal cerita menilai kepekaan harga. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa arus obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa arus obligasi secara tepat dalam rangkaian soal cerita menilai kepekaan harga. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa arus obligasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa arus obligasi dalam soal cerita menilai kepekaan harga</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; dimensi hitung terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa arus obligasi dipahami mengikuti pakem cabang Matematika Keuangan — obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Pembaca dikenalkan pada kosakata pokoknya — memeriksa arus obligasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita menilai kepekaan harga, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa arus obligasi bertumpu pada pakem cabang ini: durasi Macaulay dan convexity, imunisasi Redington. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa arus obligasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi soal cerita menilai kepekaan harga diambil kasus yang memuat memeriksa arus obligasi, lalu memeriksa arus obligasi dikerjakan mengikuti pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa arus obligasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa arus obligasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini soal cerita menilai kepekaan harga dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, memeriksa arus obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal soal cerita menilai kepekaan harga untuk dipakai pada bab berikutnya, "Menaksir perubahan harga". Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan soal cerita menilai kepekaan harga dengan pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir perubahan harga</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui contoh dua obligasi; Memeriksa kewajaran; Menyimpulkan kepekaan harga; Mencatat durasi obligasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan menaksir perubahan harga sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh dua obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh dua obligasi secara tepat dalam rangkaian menaksir perubahan harga. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh dua obligasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh dua obligasi dalam menaksir perubahan harga</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dimensi hitung terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh dua obligasi, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Unsur istilah yang menyusunnya (contoh dua obligasi) diurai lebih dulu, sebab kekeliruan pada menaksir perubahan harga umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh dua obligasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh dua obligasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir perubahan harga yang memuat contoh dua obligasi: diketahui dan ditanyakan ditulis lebih dulu, pakem amortisasi efektif bunga menurun lawan sliding pokok tetap diterapkan pada contoh dua obligasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh dua obligasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh dua obligasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir perubahan harga dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa kewajaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh dua obligasi meletakkan bekal bagi seluruh rangkaian menaksir perubahan harga. Ke depan, hasilnya diteruskan ke "Memeriksa kewajaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem durasi Macaulay dan convexity, imunisasi Redington dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh dua obligasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kewajaran secara tepat dalam rangkaian menaksir perubahan harga. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kewajaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kewajaran dalam menaksir perubahan harga</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; kerangka kerja terkait: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kewajaran, dibaca persis dalam pakem cabang Matematika Keuangan: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Unsur istilah yang menyusunnya (memeriksa kewajaran) diurai lebih dulu, sebab kekeliruan pada menaksir perubahan harga umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kewajaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kewajaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir perubahan harga yang memuat memeriksa kewajaran: diketahui dan ditanyakan ditulis lebih dulu, pakem amortisasi efektif bunga menurun lawan sliding pokok tetap diterapkan pada memeriksa kewajaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kewajaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kewajaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir perubahan harga. Ruang subbab sebelumnya ("Contoh dua obligasi") dan subbab berikutnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh dua obligasi" sebagai bekal masuk; tanpa bekal itu, memeriksa kewajaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan kepekaan harga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan kepekaan harga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan kepekaan harga secara tepat dalam rangkaian menaksir perubahan harga. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan kepekaan harga — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan kepekaan harga dalam menaksir perubahan harga</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dimensi hitung terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan kepekaan harga dipahami mengikuti pakem cabang Matematika Keuangan — anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan kepekaan harga — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir perubahan harga, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan kepekaan harga bertumpu pada pakem cabang ini: amortisasi efektif bunga menurun lawan sliding pokok tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan kepekaan harga dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir perubahan harga diambil kasus yang memuat menyimpulkan kepekaan harga, lalu menyimpulkan kepekaan harga dikerjakan mengikuti pakem durasi Macaulay dan convexity, imunisasi Redington sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan kepekaan harga dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan kepekaan harga harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir perubahan harga. Ruang subbab sebelumnya ("Memeriksa kewajaran") dan subbab berikutnya ("Mencatat durasi obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa kewajaran" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kepekaan harga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat durasi obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan menaksir perubahan harga dengan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat durasi obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat durasi obligasi secara tepat dalam rangkaian menaksir perubahan harga. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat durasi obligasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat durasi obligasi dalam menaksir perubahan harga</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; kerangka kerja terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat durasi obligasi sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (mencatat durasi obligasi) diurai lebih dulu, sebab kekeliruan pada menaksir perubahan harga umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat durasi obligasi diringkas oleh pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat durasi obligasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat durasi obligasi dari awal sampai akhir: rumusan soal, penerapan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) pada mencatat durasi obligasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat durasi obligasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat durasi obligasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir perubahan harga. Ruang subbab sebelumnya ("Menyimpulkan kepekaan harga") dan subbab berikutnya ("Latihan menghitung durasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan kepekaan harga" sebagai bekal masuk; tanpa bekal itu, mencatat durasi obligasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung durasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat durasi obligasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat durasi obligasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam menaksir perubahan harga. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung durasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung durasi secara tepat dalam rangkaian menaksir perubahan harga. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menghitung durasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung durasi dalam menaksir perubahan harga</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; dimensi hitung terkait: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menghitung durasi, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (latihan menghitung durasi) diurai lebih dulu, sebab kekeliruan pada menaksir perubahan harga umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menghitung durasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menghitung durasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir perubahan harga yang memuat latihan menghitung durasi: diketahui dan ditanyakan ditulis lebih dulu, pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi diterapkan pada latihan menghitung durasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menghitung durasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menghitung durasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir perubahan harga dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat durasi obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat durasi obligasi" sebagai bekal masuk; tanpa bekal itu, latihan menghitung durasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal menaksir perubahan harga untuk dipakai pada bab berikutnya, "Convexity dan ketepatan taksiran". Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menghitung durasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Convexity dan ketepatan taksiran</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui contoh obligasi berkupon; Memeriksa waktu tiap arus; Menyimpulkan kepekaan harga; Mencatat durasi obligasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan convexity dan ketepatan taksiran sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh obligasi berkupon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh obligasi berkupon secara tepat dalam rangkaian convexity dan ketepatan taksiran. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh obligasi berkupon dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh obligasi berkupon dalam convexity dan ketepatan taksiran</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dimensi hitung terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh obligasi berkupon dipahami mengikuti pakem cabang Matematika Keuangan — obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Istilah penyusunnya — contoh obligasi berkupon — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam convexity dan ketepatan taksiran. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh obligasi berkupon bertumpu pada pakem cabang ini: durasi Macaulay dan convexity, imunisasi Redington. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh obligasi berkupon dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi convexity dan ketepatan taksiran diambil kasus yang memuat contoh obligasi berkupon, lalu contoh obligasi berkupon dikerjakan mengikuti pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh obligasi berkupon dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh obligasi berkupon harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam convexity dan ketepatan taksiran. Ruang subbab berikutnya ("Memeriksa waktu tiap arus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh obligasi berkupon meletakkan bekal bagi seluruh rangkaian convexity dan ketepatan taksiran. Ke depan, hasilnya diteruskan ke "Memeriksa waktu tiap arus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan convexity dan ketepatan taksiran dengan pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa waktu tiap arus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa waktu tiap arus secara tepat dalam rangkaian convexity dan ketepatan taksiran. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa waktu tiap arus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa waktu tiap arus dalam convexity dan ketepatan taksiran</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; kerangka kerja terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa waktu tiap arus, dibaca persis dalam pakem cabang Matematika Keuangan: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Unsur istilah yang menyusunnya (memeriksa waktu tiap arus) diurai lebih dulu, sebab kekeliruan pada convexity dan ketepatan taksiran umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa waktu tiap arus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa waktu tiap arus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang convexity dan ketepatan taksiran yang memuat memeriksa waktu tiap arus: diketahui dan ditanyakan ditulis lebih dulu, pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus diterapkan pada memeriksa waktu tiap arus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa waktu tiap arus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa waktu tiap arus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam convexity dan ketepatan taksiran. Ruang subbab sebelumnya ("Contoh obligasi berkupon") dan subbab berikutnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh obligasi berkupon" sebagai bekal masuk; tanpa bekal itu, memeriksa waktu tiap arus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan kepekaan harga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan kepekaan harga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan kepekaan harga secara tepat dalam rangkaian convexity dan ketepatan taksiran. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan kepekaan harga — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan kepekaan harga dalam convexity dan ketepatan taksiran</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; dimensi hitung terkait: durasi Macaulay dan convexity, imunisasi Redington</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan kepekaan harga dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — menyimpulkan kepekaan harga — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam convexity dan ketepatan taksiran. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan kepekaan harga bertumpu pada pakem cabang ini: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan kepekaan harga dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi convexity dan ketepatan taksiran diambil kasus yang memuat menyimpulkan kepekaan harga, lalu menyimpulkan kepekaan harga dikerjakan mengikuti pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan kepekaan harga dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan kepekaan harga harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam convexity dan ketepatan taksiran. Ruang subbab sebelumnya ("Memeriksa waktu tiap arus") dan subbab berikutnya ("Mencatat durasi obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa waktu tiap arus" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kepekaan harga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat durasi obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan convexity dan ketepatan taksiran dengan pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat durasi obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat durasi obligasi secara tepat dalam rangkaian convexity dan ketepatan taksiran. Pada akhir subbab, pembaca sanggup membedakan mencatat durasi obligasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam convexity dan ketepatan taksiran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat durasi obligasi dalam convexity dan ketepatan taksiran</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; kerangka kerja terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat durasi obligasi, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — mencatat durasi obligasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di convexity dan ketepatan taksiran, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat durasi obligasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat durasi obligasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang convexity dan ketepatan taksiran yang memuat mencatat durasi obligasi: diketahui dan ditanyakan ditulis lebih dulu, pakem cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1) diterapkan pada mencatat durasi obligasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat durasi obligasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat durasi obligasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini convexity dan ketepatan taksiran dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan kepekaan harga") dan subbab berikutnya ("Latihan menghitung durasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan kepekaan harga" sebagai bekal masuk; tanpa bekal itu, mencatat durasi obligasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menghitung durasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mencatat durasi obligasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung durasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menghitung durasi secara tepat dalam rangkaian convexity dan ketepatan taksiran. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menghitung durasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menghitung durasi dalam convexity dan ketepatan taksiran</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; dimensi hitung terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menghitung durasi dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (latihan menghitung durasi) diurai lebih dulu, sebab kekeliruan pada convexity dan ketepatan taksiran umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menghitung durasi bertumpu pada pakem cabang ini: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menghitung durasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi convexity dan ketepatan taksiran diambil kasus yang memuat latihan menghitung durasi, lalu latihan menghitung durasi dikerjakan mengikuti pakem obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menghitung durasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menghitung durasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam convexity dan ketepatan taksiran. Ruang subbab sebelumnya ("Mencatat durasi obligasi") dan subbab berikutnya ("Memeriksa arus obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat durasi obligasi" sebagai bekal masuk; tanpa bekal itu, latihan menghitung durasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa arus obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan convexity dan ketepatan taksiran dengan pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menghitung durasi, kekeliruan khas pembaca adalah tertukar antara latihan menghitung durasi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa arus obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa arus obligasi secara tepat dalam rangkaian convexity dan ketepatan taksiran. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa arus obligasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa arus obligasi dalam convexity dan ketepatan taksiran</li>
    <li>Kerangka: durasi Macaulay dan convexity, imunisasi Redington; kerangka kerja terkait: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa arus obligasi, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — memeriksa arus obligasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam convexity dan ketepatan taksiran. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa arus obligasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa arus obligasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang convexity dan ketepatan taksiran yang memuat memeriksa arus obligasi: diketahui dan ditanyakan ditulis lebih dulu, pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik diterapkan pada memeriksa arus obligasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa arus obligasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa arus obligasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam convexity dan ketepatan taksiran. Ruang subbab sebelumnya ("Latihan menghitung durasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menghitung durasi" sebagai bekal masuk; tanpa bekal itu, memeriksa arus obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal convexity dan ketepatan taksiran untuk dipakai pada bab berikutnya, "Gabungan durasi dan convexity". Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa arus obligasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan durasi dan convexity</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui membaca soal; Menghitung; Membandingkan; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gabungan durasi dan convexity sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca soal secara tepat dalam rangkaian gabungan durasi dan convexity. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai membaca soal — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca soal dalam gabungan durasi dan convexity</li>
    <li>Kerangka: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1); dimensi hitung terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah membaca soal, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (membaca soal) diurai lebih dulu, sebab kekeliruan pada gabungan durasi dan convexity umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan Fisher: nominal = riil + inflasi secara gabungan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks membaca soal.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada membaca soal, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gabungan durasi dan convexity yang memuat membaca soal: diketahui dan ditanyakan ditulis lebih dulu, pakem amortisasi efektif bunga menurun lawan sliding pokok tetap diterapkan pada membaca soal baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada membaca soal diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada membaca soal, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gabungan durasi dan convexity. Ruang subbab berikutnya ("Menghitung") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca soal meletakkan bekal bagi seluruh rangkaian gabungan durasi dan convexity. Ke depan, hasilnya diteruskan ke "Menghitung", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada membaca soal ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan Fisher: nominal = riil + inflasi secara gabungan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung secara tepat dalam rangkaian gabungan durasi dan convexity. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menghitung — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghitung dalam gabungan durasi dan convexity</li>
    <li>Kerangka: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i; kerangka kerja terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menghitung dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (menghitung) diurai lebih dulu, sebab kekeliruan pada gabungan durasi dan convexity umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menghitung bertumpu pada pakem cabang ini: persamaan Fisher: nominal = riil + inflasi secara gabungan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menghitung dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gabungan durasi dan convexity diambil kasus yang memuat menghitung, lalu menghitung dikerjakan mengikuti pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menghitung dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menghitung harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gabungan durasi dan convexity. Ruang subbab sebelumnya ("Membaca soal") dan subbab berikutnya ("Membandingkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca soal" sebagai bekal masuk; tanpa bekal itu, menghitung kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Membandingkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan gabungan durasi dan convexity dengan pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menghitung, kekeliruan khas pembaca adalah tertukar antara menghitung dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membandingkan secara tepat dalam rangkaian gabungan durasi dan convexity. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai membandingkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membandingkan dalam gabungan durasi dan convexity</li>
    <li>Kerangka: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel; dimensi hitung terkait: nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membandingkan sebagaimana dirumuskan pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Pembaca dikenalkan pada kosakata pokoknya — membandingkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gabungan durasi dan convexity, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membandingkan diringkas oleh pakem cabang berikut: persamaan Fisher: nominal = riil + inflasi secara gabungan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi membandingkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus membandingkan dari awal sampai akhir: rumusan soal, penerapan pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel pada membandingkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data membandingkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang membandingkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gabungan durasi dan convexity. Ruang subbab sebelumnya ("Menghitung") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menghitung" sebagai bekal masuk; tanpa bekal itu, membandingkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Keuangan ditopang oleh pakem anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membandingkan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada membandingkan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gabungan durasi dan convexity. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan Fisher: nominal = riil + inflasi secara gabungan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian gabungan durasi dan convexity. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam gabungan durasi dan convexity</li>
    <li>Kerangka: persamaan Fisher: nominal = riil + inflasi secara gabungan; kerangka kerja terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa, dibaca persis dalam pakem cabang Matematika Keuangan: durasi Macaulay dan convexity, imunisasi Redington. Istilah penyusunnya — memeriksa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gabungan durasi dan convexity. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan Fisher: nominal = riil + inflasi secara gabungan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gabungan durasi dan convexity yang memuat memeriksa: diketahui dan ditanyakan ditulis lebih dulu, pakem nilai masa depan FV = PV(1+r)^n dan bunga tunggal B = M.t.i diterapkan pada memeriksa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gabungan durasi dan convexity. Ruang subbab sebelumnya ("Membandingkan") dan subbab berikutnya ("Memeriksa arus obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membandingkan" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa arus obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem amortisasi efektif bunga menurun lawan sliding pokok tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan Fisher: nominal = riil + inflasi secara gabungan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa arus obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa arus obligasi secara tepat dalam rangkaian gabungan durasi dan convexity. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa arus obligasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa arus obligasi dalam gabungan durasi dan convexity</li>
    <li>Kerangka: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap; dimensi hitung terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa arus obligasi dipahami mengikuti pakem cabang Matematika Keuangan — durasi Macaulay dan convexity, imunisasi Redington. Unsur istilah yang menyusunnya (memeriksa arus obligasi) diurai lebih dulu, sebab kekeliruan pada gabungan durasi dan convexity umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa arus obligasi bertumpu pada pakem cabang ini: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa arus obligasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gabungan durasi dan convexity diambil kasus yang memuat memeriksa arus obligasi, lalu memeriksa arus obligasi dikerjakan mengikuti pakem persamaan Fisher: nominal = riil + inflasi secara gabungan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa arus obligasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa arus obligasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gabungan durasi dan convexity. Ruang subbab sebelumnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, memeriksa arus obligasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gabungan durasi dan convexity untuk dipakai pada bab berikutnya, "Kajian kasus laporan risiko obligasi". Dalam susunan cabang Matematika Keuangan, subbab ini menempati simpul yang menghubungkan gabungan durasi dan convexity dengan pakem amortisasi efektif bunga menurun lawan sliding pokok tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa arus obligasi, kekeliruan khas pembaca adalah tertukar antara memeriksa arus obligasi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus laporan risiko obligasi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Duration dan Convexity" (Bidang Matematika, cabang Matematika Keuangan, kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi). Isi bab bergerak melalui membaca data; Menghitung; Menyimpulkan kepekaan harga; Menyusun laporan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kajian kasus laporan risiko obligasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca data secara tepat dalam rangkaian kajian kasus laporan risiko obligasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai membaca data — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data dalam kajian kasus laporan risiko obligasi</li>
    <li>Kerangka: perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus; dimensi hitung terkait: suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah membaca data, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Unsur istilah yang menyusunnya (membaca data) diurai lebih dulu, sebab kekeliruan pada kajian kasus laporan risiko obligasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks membaca data.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada membaca data, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus laporan risiko obligasi yang memuat membaca data: diketahui dan ditanyakan ditulis lebih dulu, pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik diterapkan pada membaca data baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada membaca data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada membaca data, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus laporan risiko obligasi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Menghitung") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca data meletakkan bekal bagi seluruh rangkaian kajian kasus laporan risiko obligasi. Ke depan, hasilnya diteruskan ke "Menghitung", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada membaca data ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (cost-of-carry F0 = S0 e^rT, paritas put-call, dan Black-Scholes N(d1)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung secara tepat dalam rangkaian kajian kasus laporan risiko obligasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menghitung tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghitung dalam kajian kasus laporan risiko obligasi</li>
    <li>Kerangka: amortisasi efektif bunga menurun lawan sliding pokok tetap; kerangka kerja terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menghitung, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Istilah penyusunnya — menghitung — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus laporan risiko obligasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menghitung.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menghitung, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus laporan risiko obligasi yang memuat menghitung: diketahui dan ditanyakan ditulis lebih dulu, pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel diterapkan pada menghitung baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menghitung diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menghitung, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus laporan risiko obligasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Membaca data") dan subbab berikutnya ("Menyimpulkan kepekaan harga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca data" sebagai bekal masuk; tanpa bekal itu, menghitung kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan kepekaan harga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menghitung ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan kepekaan harga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan kepekaan harga secara tepat dalam rangkaian kajian kasus laporan risiko obligasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan kepekaan harga dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan kepekaan harga dalam kajian kasus laporan risiko obligasi</li>
    <li>Kerangka: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi; dimensi hitung terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan kepekaan harga, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Unsur istilah yang menyusunnya (menyimpulkan kepekaan harga) diurai lebih dulu, sebab kekeliruan pada kajian kasus laporan risiko obligasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan kepekaan harga.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan kepekaan harga, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus laporan risiko obligasi yang memuat menyimpulkan kepekaan harga: diketahui dan ditanyakan ditulis lebih dulu, pakem suku bunga efektif (1+j_m/m)^m - 1 dan Diskonto wesel diterapkan pada menyimpulkan kepekaan harga baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan kepekaan harga diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan kepekaan harga, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus laporan risiko obligasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menghitung") dan subbab berikutnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menghitung" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kepekaan harga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyusun laporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem persamaan Fisher: nominal = riil + inflasi secara gabungan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun laporan secara tepat dalam rangkaian kajian kasus laporan risiko obligasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyusun laporan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun laporan dalam kajian kasus laporan risiko obligasi</li>
    <li>Kerangka: Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask; kerangka kerja terkait: persamaan Fisher: nominal = riil + inflasi secara gabungan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyusun laporan, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Istilah penyusunnya — menyusun laporan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus laporan risiko obligasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyusun laporan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyusun laporan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus laporan risiko obligasi yang memuat menyusun laporan: diketahui dan ditanyakan ditulis lebih dulu, pakem durasi Macaulay dan convexity, imunisasi Redington diterapkan pada menyusun laporan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyusun laporan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyusun laporan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus laporan risiko obligasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan kepekaan harga") dan subbab berikutnya ("Mencatat durasi obligasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan kepekaan harga" sebagai bekal masuk; tanpa bekal itu, menyusun laporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat durasi obligasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem perpetuitas bertumbuh PMT/(r-g) dan persamaan nilai tanggal fokus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyusun laporan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat durasi obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat durasi obligasi secara tepat dalam rangkaian kajian kasus laporan risiko obligasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat durasi obligasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat durasi obligasi dalam kajian kasus laporan risiko obligasi</li>
    <li>Kerangka: NPV lawan IRR, MWRR peka waktu lawan TWRR tautan geometrik; dimensi hitung terkait: anuitas biasa, annuity due kali (1+r), anuitas tunda dua tahap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat durasi obligasi, dibaca persis dalam pakem cabang Matematika Keuangan: obligasi: par, Diskon, premi; YTM = IRR asumsi reinvestasi. Unsur istilah yang menyusunnya (mencatat durasi obligasi) diurai lebih dulu, sebab kekeliruan pada kajian kasus laporan risiko obligasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: durasi Macaulay dan convexity, imunisasi Redington. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat durasi obligasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat durasi obligasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus laporan risiko obligasi yang memuat mencatat durasi obligasi: diketahui dan ditanyakan ditulis lebih dulu, pakem Gordon P = D1/(ke-g) dan margin laba-rugi kurs silang bid-ask diterapkan pada mencatat durasi obligasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat durasi obligasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat durasi obligasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus laporan risiko obligasi. Ruang subbab sebelumnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun laporan" sebagai bekal masuk; tanpa bekal itu, mencatat durasi obligasi kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok 05. Arus Kas Umum, Portofolio, dan Imunisasi. Pada peta cabang Matematika Keuangan, pokok ini bertumpu pada pakem persamaan Fisher: nominal = riil + inflasi secara gabungan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
