<h1>Bentuk Normal dan Fungsi Boolean</h1>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> bentuk normal konjungsi-disjungsi dan fungsi Boolean sebagai struktur kebenaran; SAT sebagai algoritma serta rangkaian gerbang menjadi milik cabang Ilmu Komputer, hukum logika dasar menjadi milik Buku 06, kombinatorika bit menjadi milik cabang Matematika Diskrit.</p>

<details>
<summary><h2>Bab 1: Literal dan suku</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui literal sebagai atom atau negasinya; Suku konjungsi; Suku disjungsi; Contoh. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan literal dan suku sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Literal sebagai atom atau negasinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan literal sebagai atom atau negasinya secara tepat dalam rangkaian literal dan suku. Pada akhir subbab, pembaca sanggup membedakan literal sebagai atom atau negasinya dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam literal dan suku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok literal sebagai atom atau negasinya dalam literal dan suku</li>
    <li>Kerangka: proposisi tertutup lawan kalimat terbuka berpredikat; dimensi hitung terkait: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah literal sebagai atom atau negasinya, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — literal sebagai atom atau negasinya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di literal dan suku, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks literal sebagai atom atau negasinya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada literal sebagai atom atau negasinya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang literal dan suku yang memuat literal sebagai atom atau negasinya: diketahui dan ditanyakan ditulis lebih dulu, pakem tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran diterapkan pada literal sebagai atom atau negasinya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada literal sebagai atom atau negasinya diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada literal sebagai atom atau negasinya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam literal dan suku. Ruang subbab berikutnya ("Suku konjungsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, literal sebagai atom atau negasinya meletakkan bekal bagi seluruh rangkaian literal dan suku. Ke depan, hasilnya diteruskan ke "Suku konjungsi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Suku konjungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan suku konjungsi secara tepat dalam rangkaian literal dan suku. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil suku konjungsi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok suku konjungsi dalam literal dan suku</li>
    <li>Kerangka: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; kerangka kerja terkait: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah suku konjungsi, dibaca persis dalam pakem cabang Logika Matematika: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Pembaca dikenalkan pada kosakata pokoknya — suku konjungsi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di literal dan suku, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks suku konjungsi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada suku konjungsi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang literal dan suku yang memuat suku konjungsi: diketahui dan ditanyakan ditulis lebih dulu, pakem kontraposisi setara implikasi, konvers terbalik arah diterapkan pada suku konjungsi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada suku konjungsi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada suku konjungsi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam literal dan suku. Ruang subbab sebelumnya ("Literal sebagai atom atau negasinya") dan subbab berikutnya ("Suku disjungsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Literal sebagai atom atau negasinya" sebagai bekal masuk; tanpa bekal itu, suku konjungsi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Suku disjungsi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Suku disjungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan suku disjungsi secara tepat dalam rangkaian literal dan suku. Pada akhir subbab, pembaca sanggup membedakan suku disjungsi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam literal dan suku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok suku disjungsi dalam literal dan suku</li>
    <li>Kerangka: kontraposisi setara implikasi, konvers terbalik arah; dimensi hitung terkait: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: suku disjungsi dipahami mengikuti pakem cabang Logika Matematika — konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Unsur istilah yang menyusunnya (suku disjungsi) diurai lebih dulu, sebab kekeliruan pada literal dan suku umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada suku disjungsi bertumpu pada pakem cabang ini: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal suku disjungsi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi literal dan suku diambil kasus yang memuat suku disjungsi, lalu suku disjungsi dikerjakan mengikuti pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data suku disjungsi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga suku disjungsi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini literal dan suku dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Suku konjungsi") dan subbab berikutnya ("Contoh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Suku konjungsi" sebagai bekal masuk; tanpa bekal itu, suku disjungsi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan literal dan suku dengan pakem hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Contoh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh secara tepat dalam rangkaian literal dan suku. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh dalam literal dan suku</li>
    <li>Kerangka: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran; kerangka kerja terkait: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh dipahami mengikuti pakem cabang Logika Matematika — bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Istilah penyusunnya — contoh — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam literal dan suku. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh bertumpu pada pakem cabang ini: proposisi tertutup lawan kalimat terbuka berpredikat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi literal dan suku diambil kasus yang memuat contoh, lalu contoh dikerjakan mengikuti pakem hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam literal dan suku. Ruang subbab sebelumnya ("Suku disjungsi") dan subbab berikutnya ("Latihan menyusun bentuk normal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Suku disjungsi" sebagai bekal masuk; tanpa bekal itu, contoh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun bentuk normal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan literal dan suku dengan pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun bentuk normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun bentuk normal secara tepat dalam rangkaian literal dan suku. Pada akhir subbab, pembaca sanggup membedakan latihan menyusun bentuk normal dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam literal dan suku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun bentuk normal dalam literal dan suku</li>
    <li>Kerangka: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm; dimensi hitung terkait: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menyusun bentuk normal, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Istilah penyusunnya — latihan menyusun bentuk normal — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam literal dan suku. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menyusun bentuk normal.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menyusun bentuk normal, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang literal dan suku yang memuat latihan menyusun bentuk normal: diketahui dan ditanyakan ditulis lebih dulu, pakem tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran diterapkan pada latihan menyusun bentuk normal baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menyusun bentuk normal diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menyusun bentuk normal, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam literal dan suku. Ruang subbab sebelumnya ("Contoh") dan subbab berikutnya ("Memeriksa tabel keluaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh" sebagai bekal masuk; tanpa bekal itu, latihan menyusun bentuk normal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa tabel keluaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem kevalidan berbeda dari kebenaran (sound vs valid) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menyusun bentuk normal ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa tabel keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa tabel keluaran secara tepat dalam rangkaian literal dan suku. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa tabel keluaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa tabel keluaran dalam literal dan suku</li>
    <li>Kerangka: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; kerangka kerja terkait: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa tabel keluaran sebagaimana dirumuskan pakem cabang Logika Matematika: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Pembaca dikenalkan pada kosakata pokoknya — memeriksa tabel keluaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di literal dan suku, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa tabel keluaran diringkas oleh pakem cabang berikut: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa tabel keluaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa tabel keluaran dari awal sampai akhir: rumusan soal, penerapan pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi pada memeriksa tabel keluaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa tabel keluaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa tabel keluaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam literal dan suku. Ruang subbab sebelumnya ("Latihan menyusun bentuk normal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun bentuk normal" sebagai bekal masuk; tanpa bekal itu, memeriksa tabel keluaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal literal dan suku untuk dipakai pada bab berikutnya, "Bentuk normal disjungtif". Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa tabel keluaran sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa tabel keluaran rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam literal dan suku. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Bentuk normal disjungtif</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui gabungan suku konjungsi; Contoh dua suku; Membaca bentuk; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bentuk normal disjungtif sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Gabungan suku konjungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gabungan suku konjungsi secara tepat dalam rangkaian bentuk normal disjungtif. Pada akhir subbab, pembaca sanggup membedakan gabungan suku konjungsi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bentuk normal disjungtif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok gabungan suku konjungsi dalam bentuk normal disjungtif</li>
    <li>Kerangka: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat; dimensi hitung terkait: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gabungan suku konjungsi, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — gabungan suku konjungsi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bentuk normal disjungtif, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gabungan suku konjungsi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gabungan suku konjungsi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bentuk normal disjungtif yang memuat gabungan suku konjungsi: diketahui dan ditanyakan ditulis lebih dulu, pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi diterapkan pada gabungan suku konjungsi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gabungan suku konjungsi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gabungan suku konjungsi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bentuk normal disjungtif dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh dua suku") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gabungan suku konjungsi meletakkan bekal bagi seluruh rangkaian bentuk normal disjungtif. Ke depan, hasilnya diteruskan ke "Contoh dua suku", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Contoh dua suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh dua suku secara tepat dalam rangkaian bentuk normal disjungtif. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh dua suku tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh dua suku dalam bentuk normal disjungtif</li>
    <li>Kerangka: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal; kerangka kerja terkait: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh dua suku sebagaimana dirumuskan pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Istilah penyusunnya — contoh dua suku — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bentuk normal disjungtif. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh dua suku diringkas oleh pakem cabang berikut: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh dua suku pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh dua suku dari awal sampai akhir: rumusan soal, penerapan pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi pada contoh dua suku, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh dua suku yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh dua suku dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bentuk normal disjungtif. Ruang subbab sebelumnya ("Gabungan suku konjungsi") dan subbab berikutnya ("Membaca bentuk") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Gabungan suku konjungsi" sebagai bekal masuk; tanpa bekal itu, contoh dua suku kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Membaca bentuk", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem kevalidan berbeda dari kebenaran (sound vs valid); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh dua suku sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh dua suku rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bentuk normal disjungtif. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Membaca bentuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca bentuk secara tepat dalam rangkaian bentuk normal disjungtif. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok membaca bentuk tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca bentuk dalam bentuk normal disjungtif</li>
    <li>Kerangka: induksi matematis: basis lalu langkah, dan rekursi Fibonacci; dimensi hitung terkait: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: membaca bentuk dipahami mengikuti pakem cabang Logika Matematika — hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Istilah penyusunnya — membaca bentuk — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bentuk normal disjungtif. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada membaca bentuk bertumpu pada pakem cabang ini: kevalidan berbeda dari kebenaran (sound vs valid). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal membaca bentuk dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bentuk normal disjungtif diambil kasus yang memuat membaca bentuk, lalu membaca bentuk dikerjakan mengikuti pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data membaca bentuk dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga membaca bentuk harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bentuk normal disjungtif. Ruang subbab sebelumnya ("Contoh dua suku") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh dua suku" sebagai bekal masuk; tanpa bekal itu, membaca bentuk kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan bentuk normal disjungtif dengan pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian bentuk normal disjungtif. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam bentuk normal disjungtif</li>
    <li>Kerangka: kevalidan berbeda dari kebenaran (sound vs valid); kerangka kerja terkait: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — memeriksa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bentuk normal disjungtif, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bentuk normal disjungtif yang memuat memeriksa: diketahui dan ditanyakan ditulis lebih dulu, pakem proposisi tertutup lawan kalimat terbuka berpredikat diterapkan pada memeriksa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bentuk normal disjungtif. Ruang subbab sebelumnya ("Membaca bentuk") dan subbab berikutnya ("Memeriksa tabel keluaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca bentuk" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa tabel keluaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem kevalidan berbeda dari kebenaran (sound vs valid) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa tabel keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa tabel keluaran secara tepat dalam rangkaian bentuk normal disjungtif. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa tabel keluaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa tabel keluaran dalam bentuk normal disjungtif</li>
    <li>Kerangka: proposisi tertutup lawan kalimat terbuka berpredikat; dimensi hitung terkait: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa tabel keluaran dipahami mengikuti pakem cabang Logika Matematika — hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Unsur istilah yang menyusunnya (memeriksa tabel keluaran) diurai lebih dulu, sebab kekeliruan pada bentuk normal disjungtif umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa tabel keluaran bertumpu pada pakem cabang ini: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa tabel keluaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bentuk normal disjungtif diambil kasus yang memuat memeriksa tabel keluaran, lalu memeriksa tabel keluaran dikerjakan mengikuti pakem proposisi tertutup lawan kalimat terbuka berpredikat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa tabel keluaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa tabel keluaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bentuk normal disjungtif. Ruang subbab sebelumnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, memeriksa tabel keluaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bentuk normal disjungtif untuk dipakai pada bab berikutnya, "Bentuk normal konjungtif". Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan bentuk normal disjungtif dengan pakem kontraposisi setara implikasi, konvers terbalik arah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Bentuk normal konjungtif</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui gabungan suku disjungsi; Contoh dua suku; Membaca bentuk; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bentuk normal konjungtif sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Gabungan suku disjungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gabungan suku disjungsi secara tepat dalam rangkaian bentuk normal konjungtif. Pada akhir subbab, pembaca sanggup membedakan gabungan suku disjungsi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bentuk normal konjungtif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok gabungan suku disjungsi dalam bentuk normal konjungtif</li>
    <li>Kerangka: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; dimensi hitung terkait: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gabungan suku disjungsi dipahami mengikuti pakem cabang Logika Matematika — hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Istilah penyusunnya — gabungan suku disjungsi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bentuk normal konjungtif. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gabungan suku disjungsi bertumpu pada pakem cabang ini: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gabungan suku disjungsi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bentuk normal konjungtif diambil kasus yang memuat gabungan suku disjungsi, lalu gabungan suku disjungsi dikerjakan mengikuti pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gabungan suku disjungsi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gabungan suku disjungsi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bentuk normal konjungtif. Ruang subbab berikutnya ("Contoh dua suku") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gabungan suku disjungsi meletakkan bekal bagi seluruh rangkaian bentuk normal konjungtif. Ke depan, hasilnya diteruskan ke "Contoh dua suku", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan bentuk normal konjungtif dengan pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh dua suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh dua suku secara tepat dalam rangkaian bentuk normal konjungtif. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh dua suku dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh dua suku dalam bentuk normal konjungtif</li>
    <li>Kerangka: kontraposisi setara implikasi, konvers terbalik arah; kerangka kerja terkait: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh dua suku, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Istilah penyusunnya — contoh dua suku — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bentuk normal konjungtif. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh dua suku.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh dua suku, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bentuk normal konjungtif yang memuat contoh dua suku: diketahui dan ditanyakan ditulis lebih dulu, pakem kevalidan berbeda dari kebenaran (sound vs valid) diterapkan pada contoh dua suku baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh dua suku diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh dua suku, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bentuk normal konjungtif. Ruang subbab sebelumnya ("Gabungan suku disjungsi") dan subbab berikutnya ("Membaca bentuk") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Gabungan suku disjungsi" sebagai bekal masuk; tanpa bekal itu, contoh dua suku kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Membaca bentuk", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh dua suku ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Membaca bentuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca bentuk secara tepat dalam rangkaian bentuk normal konjungtif. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai membaca bentuk — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca bentuk dalam bentuk normal konjungtif</li>
    <li>Kerangka: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran; dimensi hitung terkait: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: membaca bentuk dipahami mengikuti pakem cabang Logika Matematika — hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — membaca bentuk — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bentuk normal konjungtif, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada membaca bentuk bertumpu pada pakem cabang ini: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal membaca bentuk dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bentuk normal konjungtif diambil kasus yang memuat membaca bentuk, lalu membaca bentuk dikerjakan mengikuti pakem kevalidan berbeda dari kebenaran (sound vs valid) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data membaca bentuk dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga membaca bentuk harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bentuk normal konjungtif dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh dua suku") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh dua suku" sebagai bekal masuk; tanpa bekal itu, membaca bentuk kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan bentuk normal konjungtif dengan pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian bentuk normal konjungtif. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam bentuk normal konjungtif</li>
    <li>Kerangka: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm; kerangka kerja terkait: induksi matematis: basis lalu langkah, dan rekursi Fibonacci</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa sebagaimana dirumuskan pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Unsur istilah yang menyusunnya (memeriksa) diurai lebih dulu, sebab kekeliruan pada bentuk normal konjungtif umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa diringkas oleh pakem cabang berikut: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa dari awal sampai akhir: rumusan soal, penerapan pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi pada memeriksa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bentuk normal konjungtif. Ruang subbab sebelumnya ("Membaca bentuk") dan subbab berikutnya ("Menuliskan fungsi akhir") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca bentuk" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menuliskan fungsi akhir", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem proposisi tertutup lawan kalimat terbuka berpredikat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Menuliskan fungsi akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menuliskan fungsi akhir secara tepat dalam rangkaian bentuk normal konjungtif. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menuliskan fungsi akhir tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menuliskan fungsi akhir dalam bentuk normal konjungtif</li>
    <li>Kerangka: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; dimensi hitung terkait: induksi matematis: basis lalu langkah, dan rekursi Fibonacci</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menuliskan fungsi akhir, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — menuliskan fungsi akhir — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bentuk normal konjungtif, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menuliskan fungsi akhir.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menuliskan fungsi akhir, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bentuk normal konjungtif yang memuat menuliskan fungsi akhir: diketahui dan ditanyakan ditulis lebih dulu, pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi diterapkan pada menuliskan fungsi akhir baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menuliskan fungsi akhir diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menuliskan fungsi akhir, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bentuk normal konjungtif. Ruang subbab sebelumnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, menuliskan fungsi akhir kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bentuk normal konjungtif untuk dipakai pada bab berikutnya, "Membuat bentuk normal dari tabel". Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Membuat bentuk normal dari tabel</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui mengambil baris benar; Menuliskan suku; Menggabungkan; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan membuat bentuk normal dari tabel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mengambil baris benar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengambil baris benar secara tepat dalam rangkaian membuat bentuk normal dari tabel. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mengambil baris benar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mengambil baris benar dalam membuat bentuk normal dari tabel</li>
    <li>Kerangka: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat; dimensi hitung terkait: induksi matematis: basis lalu langkah, dan rekursi Fibonacci</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mengambil baris benar dipahami mengikuti pakem cabang Logika Matematika — hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Unsur istilah yang menyusunnya (mengambil baris benar) diurai lebih dulu, sebab kekeliruan pada membuat bentuk normal dari tabel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mengambil baris benar bertumpu pada pakem cabang ini: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mengambil baris benar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi membuat bentuk normal dari tabel diambil kasus yang memuat mengambil baris benar, lalu mengambil baris benar dikerjakan mengikuti pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mengambil baris benar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mengambil baris benar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam membuat bentuk normal dari tabel. Ruang subbab berikutnya ("Menuliskan suku") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, mengambil baris benar meletakkan bekal bagi seluruh rangkaian membuat bentuk normal dari tabel. Ke depan, hasilnya diteruskan ke "Menuliskan suku", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan membuat bentuk normal dari tabel dengan pakem proposisi tertutup lawan kalimat terbuka berpredikat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Menuliskan suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menuliskan suku secara tepat dalam rangkaian membuat bentuk normal dari tabel. Pada akhir subbab, pembaca sanggup membedakan menuliskan suku dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam membuat bentuk normal dari tabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menuliskan suku dalam membuat bentuk normal dari tabel</li>
    <li>Kerangka: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal; kerangka kerja terkait: kevalidan berbeda dari kebenaran (sound vs valid)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menuliskan suku sebagaimana dirumuskan pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Unsur istilah yang menyusunnya (menuliskan suku) diurai lebih dulu, sebab kekeliruan pada membuat bentuk normal dari tabel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menuliskan suku diringkas oleh pakem cabang berikut: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menuliskan suku pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menuliskan suku dari awal sampai akhir: rumusan soal, penerapan pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi pada menuliskan suku, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menuliskan suku yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menuliskan suku dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam membuat bentuk normal dari tabel. Ruang subbab sebelumnya ("Mengambil baris benar") dan subbab berikutnya ("Menggabungkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mengambil baris benar" sebagai bekal masuk; tanpa bekal itu, menuliskan suku kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menggabungkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menuliskan suku sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Menggabungkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menggabungkan secara tepat dalam rangkaian membuat bentuk normal dari tabel. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menggabungkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menggabungkan dalam membuat bentuk normal dari tabel</li>
    <li>Kerangka: induksi matematis: basis lalu langkah, dan rekursi Fibonacci; dimensi hitung terkait: kevalidan berbeda dari kebenaran (sound vs valid)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menggabungkan sebagaimana dirumuskan pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — menggabungkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di membuat bentuk normal dari tabel, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menggabungkan diringkas oleh pakem cabang berikut: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menggabungkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menggabungkan dari awal sampai akhir: rumusan soal, penerapan pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat pada menggabungkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menggabungkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menggabungkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini membuat bentuk normal dari tabel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menuliskan suku") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menuliskan suku" sebagai bekal masuk; tanpa bekal itu, menggabungkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menggabungkan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian membuat bentuk normal dari tabel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam membuat bentuk normal dari tabel</li>
    <li>Kerangka: kevalidan berbeda dari kebenaran (sound vs valid); kerangka kerja terkait: kevalidan berbeda dari kebenaran (sound vs valid)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa sebagaimana dirumuskan pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Istilah penyusunnya — memeriksa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam membuat bentuk normal dari tabel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa diringkas oleh pakem cabang berikut: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa dari awal sampai akhir: rumusan soal, penerapan pakem kontraposisi setara implikasi, konvers terbalik arah pada memeriksa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini membuat bentuk normal dari tabel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menggabungkan") dan subbab berikutnya ("Latihan menyusun bentuk normal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menggabungkan" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun bentuk normal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun bentuk normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun bentuk normal secara tepat dalam rangkaian membuat bentuk normal dari tabel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menyusun bentuk normal dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun bentuk normal dalam membuat bentuk normal dari tabel</li>
    <li>Kerangka: proposisi tertutup lawan kalimat terbuka berpredikat; dimensi hitung terkait: proposisi tertutup lawan kalimat terbuka berpredikat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menyusun bentuk normal dipahami mengikuti pakem cabang Logika Matematika — hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Unsur istilah yang menyusunnya (latihan menyusun bentuk normal) diurai lebih dulu, sebab kekeliruan pada membuat bentuk normal dari tabel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menyusun bentuk normal bertumpu pada pakem cabang ini: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menyusun bentuk normal dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi membuat bentuk normal dari tabel diambil kasus yang memuat latihan menyusun bentuk normal, lalu latihan menyusun bentuk normal dikerjakan mengikuti pakem kontraposisi setara implikasi, konvers terbalik arah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menyusun bentuk normal dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menyusun bentuk normal harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam membuat bentuk normal dari tabel. Ruang subbab sebelumnya ("Memeriksa") dan subbab berikutnya ("Memeriksa tabel keluaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, latihan menyusun bentuk normal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa tabel keluaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan membuat bentuk normal dari tabel dengan pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menyusun bentuk normal, kekeliruan khas pembaca adalah tertukar antara latihan menyusun bentuk normal dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa tabel keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa tabel keluaran secara tepat dalam rangkaian membuat bentuk normal dari tabel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa tabel keluaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa tabel keluaran dalam membuat bentuk normal dari tabel</li>
    <li>Kerangka: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; kerangka kerja terkait: proposisi tertutup lawan kalimat terbuka berpredikat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa tabel keluaran, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — memeriksa tabel keluaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di membuat bentuk normal dari tabel, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa tabel keluaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa tabel keluaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang membuat bentuk normal dari tabel yang memuat memeriksa tabel keluaran: diketahui dan ditanyakan ditulis lebih dulu, pakem kontraposisi setara implikasi, konvers terbalik arah diterapkan pada memeriksa tabel keluaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa tabel keluaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa tabel keluaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam membuat bentuk normal dari tabel. Ruang subbab sebelumnya ("Latihan menyusun bentuk normal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun bentuk normal" sebagai bekal masuk; tanpa bekal itu, memeriksa tabel keluaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal membuat bentuk normal dari tabel untuk dipakai pada bab berikutnya, "Bentuk normal dari baris salah". Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bentuk normal dari baris salah</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui mengambil baris salah; Menuliskan suku; Menggabungkan; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bentuk normal dari baris salah sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mengambil baris salah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengambil baris salah secara tepat dalam rangkaian bentuk normal dari baris salah. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mengambil baris salah — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mengambil baris salah dalam bentuk normal dari baris salah</li>
    <li>Kerangka: kontraposisi setara implikasi, konvers terbalik arah; dimensi hitung terkait: proposisi tertutup lawan kalimat terbuka berpredikat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mengambil baris salah sebagaimana dirumuskan pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Istilah penyusunnya — mengambil baris salah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bentuk normal dari baris salah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mengambil baris salah diringkas oleh pakem cabang berikut: kevalidan berbeda dari kebenaran (sound vs valid). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mengambil baris salah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mengambil baris salah dari awal sampai akhir: rumusan soal, penerapan pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci pada mengambil baris salah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mengambil baris salah yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mengambil baris salah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bentuk normal dari baris salah dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Menuliskan suku") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, mengambil baris salah meletakkan bekal bagi seluruh rangkaian bentuk normal dari baris salah. Ke depan, hasilnya diteruskan ke "Menuliskan suku", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mengambil baris salah sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Menuliskan suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menuliskan suku secara tepat dalam rangkaian bentuk normal dari baris salah. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menuliskan suku tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menuliskan suku dalam bentuk normal dari baris salah</li>
    <li>Kerangka: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran; kerangka kerja terkait: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menuliskan suku dipahami mengikuti pakem cabang Logika Matematika — hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Unsur istilah yang menyusunnya (menuliskan suku) diurai lebih dulu, sebab kekeliruan pada bentuk normal dari baris salah umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menuliskan suku bertumpu pada pakem cabang ini: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menuliskan suku dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bentuk normal dari baris salah diambil kasus yang memuat menuliskan suku, lalu menuliskan suku dikerjakan mengikuti pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menuliskan suku dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menuliskan suku harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bentuk normal dari baris salah dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mengambil baris salah") dan subbab berikutnya ("Menggabungkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mengambil baris salah" sebagai bekal masuk; tanpa bekal itu, menuliskan suku kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menggabungkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan bentuk normal dari baris salah dengan pakem kevalidan berbeda dari kebenaran (sound vs valid); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menggabungkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menggabungkan secara tepat dalam rangkaian bentuk normal dari baris salah. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menggabungkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menggabungkan dalam bentuk normal dari baris salah</li>
    <li>Kerangka: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm; dimensi hitung terkait: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menggabungkan dipahami mengikuti pakem cabang Logika Matematika — hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Istilah penyusunnya — menggabungkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bentuk normal dari baris salah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menggabungkan bertumpu pada pakem cabang ini: kevalidan berbeda dari kebenaran (sound vs valid). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menggabungkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bentuk normal dari baris salah diambil kasus yang memuat menggabungkan, lalu menggabungkan dikerjakan mengikuti pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menggabungkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menggabungkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bentuk normal dari baris salah. Ruang subbab sebelumnya ("Menuliskan suku") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menuliskan suku" sebagai bekal masuk; tanpa bekal itu, menggabungkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan bentuk normal dari baris salah dengan pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian bentuk normal dari baris salah. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam bentuk normal dari baris salah</li>
    <li>Kerangka: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; kerangka kerja terkait: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa dipahami mengikuti pakem cabang Logika Matematika — hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — memeriksa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bentuk normal dari baris salah, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa bertumpu pada pakem cabang ini: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bentuk normal dari baris salah diambil kasus yang memuat memeriksa, lalu memeriksa dikerjakan mengikuti pakem kevalidan berbeda dari kebenaran (sound vs valid) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bentuk normal dari baris salah dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menggabungkan") dan subbab berikutnya ("Memeriksa tabel keluaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menggabungkan" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa tabel keluaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan bentuk normal dari baris salah dengan pakem tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa, kekeliruan khas pembaca adalah tertukar antara memeriksa dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa tabel keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa tabel keluaran secara tepat dalam rangkaian bentuk normal dari baris salah. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa tabel keluaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa tabel keluaran dalam bentuk normal dari baris salah</li>
    <li>Kerangka: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat; dimensi hitung terkait: kontraposisi setara implikasi, konvers terbalik arah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa tabel keluaran sebagaimana dirumuskan pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — memeriksa tabel keluaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bentuk normal dari baris salah, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa tabel keluaran diringkas oleh pakem cabang berikut: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa tabel keluaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa tabel keluaran dari awal sampai akhir: rumusan soal, penerapan pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat pada memeriksa tabel keluaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa tabel keluaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa tabel keluaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bentuk normal dari baris salah. Ruang subbab sebelumnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, memeriksa tabel keluaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bentuk normal dari baris salah untuk dipakai pada bab berikutnya, "Minterm dan maxterm". Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem proposisi tertutup lawan kalimat terbuka berpredikat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa tabel keluaran sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Minterm dan maxterm</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui pengertian minterm; Pengertian maxterm; Contoh dua atom; Menandai. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan minterm dan maxterm sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian minterm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengertian minterm secara tepat dalam rangkaian minterm dan maxterm. Pada akhir subbab, pembaca sanggup membedakan pengertian minterm dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam minterm dan maxterm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian minterm dalam minterm dan maxterm</li>
    <li>Kerangka: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal; dimensi hitung terkait: kontraposisi setara implikasi, konvers terbalik arah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengertian minterm sebagaimana dirumuskan pakem cabang Logika Matematika: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Istilah penyusunnya — pengertian minterm — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam minterm dan maxterm. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengertian minterm diringkas oleh pakem cabang berikut: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengertian minterm pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengertian minterm dari awal sampai akhir: rumusan soal, penerapan pakem hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm pada pengertian minterm, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengertian minterm yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengertian minterm dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini minterm dan maxterm dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Pengertian maxterm") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pengertian minterm meletakkan bekal bagi seluruh rangkaian minterm dan maxterm. Ke depan, hasilnya diteruskan ke "Pengertian maxterm", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem proposisi tertutup lawan kalimat terbuka berpredikat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengertian minterm sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pengertian minterm rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam minterm dan maxterm. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Pengertian maxterm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengertian maxterm secara tepat dalam rangkaian minterm dan maxterm. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pengertian maxterm tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian maxterm dalam minterm dan maxterm</li>
    <li>Kerangka: induksi matematis: basis lalu langkah, dan rekursi Fibonacci; kerangka kerja terkait: kontraposisi setara implikasi, konvers terbalik arah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengertian maxterm dipahami mengikuti pakem cabang Logika Matematika — bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Istilah penyusunnya — pengertian maxterm — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam minterm dan maxterm. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengertian maxterm bertumpu pada pakem cabang ini: kontraposisi setara implikasi, konvers terbalik arah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengertian maxterm dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi minterm dan maxterm diambil kasus yang memuat pengertian maxterm, lalu pengertian maxterm dikerjakan mengikuti pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengertian maxterm dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengertian maxterm harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini minterm dan maxterm dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian minterm") dan subbab berikutnya ("Contoh dua atom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian minterm" sebagai bekal masuk; tanpa bekal itu, pengertian maxterm kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh dua atom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan minterm dan maxterm dengan pakem proposisi tertutup lawan kalimat terbuka berpredikat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Contoh dua atom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh dua atom secara tepat dalam rangkaian minterm dan maxterm. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh dua atom dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh dua atom dalam minterm dan maxterm</li>
    <li>Kerangka: kevalidan berbeda dari kebenaran (sound vs valid); dimensi hitung terkait: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh dua atom dipahami mengikuti pakem cabang Logika Matematika — bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Unsur istilah yang menyusunnya (contoh dua atom) diurai lebih dulu, sebab kekeliruan pada minterm dan maxterm umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh dua atom bertumpu pada pakem cabang ini: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh dua atom dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi minterm dan maxterm diambil kasus yang memuat contoh dua atom, lalu contoh dua atom dikerjakan mengikuti pakem kevalidan berbeda dari kebenaran (sound vs valid) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh dua atom dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh dua atom harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam minterm dan maxterm. Ruang subbab sebelumnya ("Pengertian maxterm") dan subbab berikutnya ("Menandai") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian maxterm" sebagai bekal masuk; tanpa bekal itu, contoh dua atom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menandai", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan minterm dan maxterm dengan pakem tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh dua atom, kekeliruan khas pembaca adalah tertukar antara contoh dua atom dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Menandai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menandai secara tepat dalam rangkaian minterm dan maxterm. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menandai — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menandai dalam minterm dan maxterm</li>
    <li>Kerangka: proposisi tertutup lawan kalimat terbuka berpredikat; kerangka kerja terkait: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menandai dipahami mengikuti pakem cabang Logika Matematika — hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Istilah penyusunnya — menandai — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam minterm dan maxterm. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menandai bertumpu pada pakem cabang ini: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menandai dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi minterm dan maxterm diambil kasus yang memuat menandai, lalu menandai dikerjakan mengikuti pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menandai dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menandai harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam minterm dan maxterm. Ruang subbab sebelumnya ("Contoh dua atom") dan subbab berikutnya ("Menuliskan fungsi akhir") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh dua atom" sebagai bekal masuk; tanpa bekal itu, menandai kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menuliskan fungsi akhir", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan minterm dan maxterm dengan pakem kevalidan berbeda dari kebenaran (sound vs valid); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Menuliskan fungsi akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menuliskan fungsi akhir secara tepat dalam rangkaian minterm dan maxterm. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menuliskan fungsi akhir dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menuliskan fungsi akhir dalam minterm dan maxterm</li>
    <li>Kerangka: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; dimensi hitung terkait: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menuliskan fungsi akhir, dibaca persis dalam pakem cabang Logika Matematika: proposisi tertutup lawan kalimat terbuka berpredikat. Unsur istilah yang menyusunnya (menuliskan fungsi akhir) diurai lebih dulu, sebab kekeliruan pada minterm dan maxterm umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menuliskan fungsi akhir.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menuliskan fungsi akhir, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang minterm dan maxterm yang memuat menuliskan fungsi akhir: diketahui dan ditanyakan ditulis lebih dulu, pakem kevalidan berbeda dari kebenaran (sound vs valid) diterapkan pada menuliskan fungsi akhir baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menuliskan fungsi akhir diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menuliskan fungsi akhir, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini minterm dan maxterm dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menandai") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menandai" sebagai bekal masuk; tanpa bekal itu, menuliskan fungsi akhir kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal minterm dan maxterm untuk dipakai pada bab berikutnya, "Fungsi Boolean". Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Fungsi Boolean</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui masukan dan keluaran dua nilai; Tabel fungsi; Contoh sakelar; Menuliskan fungsi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan fungsi Boolean sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Masukan dan keluaran dua nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masukan dan keluaran dua nilai secara tepat dalam rangkaian fungsi Boolean. Pada akhir subbab, pembaca sanggup membedakan masukan dari keluaran dua nilai dan memilih pendekatan yang tepat untuk masing-masing di dalam fungsi Boolean.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok masukan dalam fungsi Boolean</li>
    <li>Pokok keluaran dua nilai pada subbab ini</li>
    <li>Kerangka: kontraposisi setara implikasi, konvers terbalik arah; dimensi hitung terkait: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti masukan dan keluaran dua nilai sebagaimana dirumuskan pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — masukan; keluaran dua nilai — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fungsi Boolean, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur masukan dan keluaran dua nilai diringkas oleh pakem cabang berikut: kontraposisi setara implikasi, konvers terbalik arah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi masukan dan keluaran dua nilai pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus masukan dari awal sampai akhir: rumusan soal, penerapan pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci pada masukan dan keluaran dua nilai, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data masukan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang masukan dan keluaran dua nilai dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fungsi Boolean dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Tabel fungsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, masukan dan keluaran dua nilai meletakkan bekal bagi seluruh rangkaian fungsi Boolean. Ke depan, hasilnya diteruskan ke "Tabel fungsi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil masukan dan keluaran dua nilai sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Tabel fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel fungsi secara tepat dalam rangkaian fungsi Boolean. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tabel fungsi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok tabel fungsi dalam fungsi Boolean</li>
    <li>Kerangka: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran; kerangka kerja terkait: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tabel fungsi, dibaca persis dalam pakem cabang Logika Matematika: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Istilah penyusunnya — tabel fungsi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fungsi Boolean. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tabel fungsi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tabel fungsi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fungsi Boolean yang memuat tabel fungsi: diketahui dan ditanyakan ditulis lebih dulu, pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal diterapkan pada tabel fungsi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tabel fungsi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tabel fungsi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fungsi Boolean. Ruang subbab sebelumnya ("Masukan dan keluaran dua nilai") dan subbab berikutnya ("Contoh sakelar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Masukan dan keluaran dua nilai" sebagai bekal masuk; tanpa bekal itu, tabel fungsi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh sakelar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Contoh sakelar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh sakelar secara tepat dalam rangkaian fungsi Boolean. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh sakelar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh sakelar dalam fungsi Boolean</li>
    <li>Kerangka: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm; dimensi hitung terkait: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh sakelar sebagaimana dirumuskan pakem cabang Logika Matematika: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Unsur istilah yang menyusunnya (contoh sakelar) diurai lebih dulu, sebab kekeliruan pada fungsi Boolean umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh sakelar diringkas oleh pakem cabang berikut: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh sakelar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh sakelar dari awal sampai akhir: rumusan soal, penerapan pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi pada contoh sakelar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh sakelar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh sakelar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fungsi Boolean dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Tabel fungsi") dan subbab berikutnya ("Menuliskan fungsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Tabel fungsi" sebagai bekal masuk; tanpa bekal itu, contoh sakelar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menuliskan fungsi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem kevalidan berbeda dari kebenaran (sound vs valid); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh sakelar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Menuliskan fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menuliskan fungsi secara tepat dalam rangkaian fungsi Boolean. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menuliskan fungsi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menuliskan fungsi dalam fungsi Boolean</li>
    <li>Kerangka: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; kerangka kerja terkait: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menuliskan fungsi, dibaca persis dalam pakem cabang Logika Matematika: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Istilah penyusunnya — menuliskan fungsi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fungsi Boolean. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kevalidan berbeda dari kebenaran (sound vs valid). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menuliskan fungsi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menuliskan fungsi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fungsi Boolean yang memuat menuliskan fungsi: diketahui dan ditanyakan ditulis lebih dulu, pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal diterapkan pada menuliskan fungsi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menuliskan fungsi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menuliskan fungsi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fungsi Boolean dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh sakelar") dan subbab berikutnya ("Latihan menyusun bentuk normal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh sakelar" sebagai bekal masuk; tanpa bekal itu, menuliskan fungsi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun bentuk normal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun bentuk normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun bentuk normal secara tepat dalam rangkaian fungsi Boolean. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menyusun bentuk normal — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun bentuk normal dalam fungsi Boolean</li>
    <li>Kerangka: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat; dimensi hitung terkait: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menyusun bentuk normal dipahami mengikuti pakem cabang Logika Matematika — hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Unsur istilah yang menyusunnya (latihan menyusun bentuk normal) diurai lebih dulu, sebab kekeliruan pada fungsi Boolean umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menyusun bentuk normal bertumpu pada pakem cabang ini: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menyusun bentuk normal dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fungsi Boolean diambil kasus yang memuat latihan menyusun bentuk normal, lalu latihan menyusun bentuk normal dikerjakan mengikuti pakem tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menyusun bentuk normal dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menyusun bentuk normal harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fungsi Boolean. Ruang subbab sebelumnya ("Menuliskan fungsi") dan subbab berikutnya ("Memeriksa tabel keluaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menuliskan fungsi" sebagai bekal masuk; tanpa bekal itu, latihan menyusun bentuk normal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa tabel keluaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan fungsi Boolean dengan pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menyusun bentuk normal, kekeliruan khas pembaca adalah tertukar antara latihan menyusun bentuk normal dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa tabel keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa tabel keluaran secara tepat dalam rangkaian fungsi Boolean. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa tabel keluaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa tabel keluaran dalam fungsi Boolean</li>
    <li>Kerangka: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal; kerangka kerja terkait: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa tabel keluaran dipahami mengikuti pakem cabang Logika Matematika — tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Unsur istilah yang menyusunnya (memeriksa tabel keluaran) diurai lebih dulu, sebab kekeliruan pada fungsi Boolean umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa tabel keluaran bertumpu pada pakem cabang ini: kontraposisi setara implikasi, konvers terbalik arah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa tabel keluaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fungsi Boolean diambil kasus yang memuat memeriksa tabel keluaran, lalu memeriksa tabel keluaran dikerjakan mengikuti pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa tabel keluaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa tabel keluaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fungsi Boolean. Ruang subbab sebelumnya ("Latihan menyusun bentuk normal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun bentuk normal" sebagai bekal masuk; tanpa bekal itu, memeriksa tabel keluaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal fungsi Boolean untuk dipakai pada bab berikutnya, "Menyusun fungsi dari tabel". Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan fungsi Boolean dengan pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Menyusun fungsi dari tabel</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui membaca keluaran; Memilih minterm; Menuliskan jumlah suku; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan menyusun fungsi dari tabel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca keluaran secara tepat dalam rangkaian menyusun fungsi dari tabel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai membaca keluaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca keluaran dalam menyusun fungsi dari tabel</li>
    <li>Kerangka: induksi matematis: basis lalu langkah, dan rekursi Fibonacci; dimensi hitung terkait: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membaca keluaran sebagaimana dirumuskan pakem cabang Logika Matematika: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Unsur istilah yang menyusunnya (membaca keluaran) diurai lebih dulu, sebab kekeliruan pada menyusun fungsi dari tabel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membaca keluaran diringkas oleh pakem cabang berikut: proposisi tertutup lawan kalimat terbuka berpredikat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi membaca keluaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus membaca keluaran dari awal sampai akhir: rumusan soal, penerapan pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi pada membaca keluaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data membaca keluaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang membaca keluaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menyusun fungsi dari tabel. Ruang subbab berikutnya ("Memilih minterm") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca keluaran meletakkan bekal bagi seluruh rangkaian menyusun fungsi dari tabel. Ke depan, hasilnya diteruskan ke "Memilih minterm", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membaca keluaran sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memilih minterm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memilih minterm secara tepat dalam rangkaian menyusun fungsi dari tabel. Pada akhir subbab, pembaca sanggup membedakan memilih minterm dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menyusun fungsi dari tabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memilih minterm dalam menyusun fungsi dari tabel</li>
    <li>Kerangka: kevalidan berbeda dari kebenaran (sound vs valid); kerangka kerja terkait: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memilih minterm, dibaca persis dalam pakem cabang Logika Matematika: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Unsur istilah yang menyusunnya (memilih minterm) diurai lebih dulu, sebab kekeliruan pada menyusun fungsi dari tabel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memilih minterm.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memilih minterm, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menyusun fungsi dari tabel yang memuat memilih minterm: diketahui dan ditanyakan ditulis lebih dulu, pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci diterapkan pada memilih minterm baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memilih minterm diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memilih minterm, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menyusun fungsi dari tabel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Membaca keluaran") dan subbab berikutnya ("Menuliskan jumlah suku") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca keluaran" sebagai bekal masuk; tanpa bekal itu, memilih minterm kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menuliskan jumlah suku", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem kontraposisi setara implikasi, konvers terbalik arah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memilih minterm ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Menuliskan jumlah suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menuliskan jumlah suku secara tepat dalam rangkaian menyusun fungsi dari tabel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menuliskan jumlah suku dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menuliskan jumlah suku dalam menyusun fungsi dari tabel</li>
    <li>Kerangka: proposisi tertutup lawan kalimat terbuka berpredikat; dimensi hitung terkait: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menuliskan jumlah suku dipahami mengikuti pakem cabang Logika Matematika — tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Istilah penyusunnya — menuliskan jumlah suku — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menyusun fungsi dari tabel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menuliskan jumlah suku bertumpu pada pakem cabang ini: induksi matematis: basis lalu langkah, dan rekursi Fibonacci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menuliskan jumlah suku dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menyusun fungsi dari tabel diambil kasus yang memuat menuliskan jumlah suku, lalu menuliskan jumlah suku dikerjakan mengikuti pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menuliskan jumlah suku dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menuliskan jumlah suku harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menyusun fungsi dari tabel. Ruang subbab sebelumnya ("Memilih minterm") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memilih minterm" sebagai bekal masuk; tanpa bekal itu, menuliskan jumlah suku kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan menyusun fungsi dari tabel dengan pakem kevalidan berbeda dari kebenaran (sound vs valid); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian menyusun fungsi dari tabel. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam menyusun fungsi dari tabel</li>
    <li>Kerangka: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; kerangka kerja terkait: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa, dibaca persis dalam pakem cabang Logika Matematika: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Istilah penyusunnya — memeriksa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menyusun fungsi dari tabel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menyusun fungsi dari tabel yang memuat memeriksa: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm diterapkan pada memeriksa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menyusun fungsi dari tabel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menuliskan jumlah suku") dan subbab berikutnya ("Memeriksa tabel keluaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menuliskan jumlah suku" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa tabel keluaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa tabel keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa tabel keluaran secara tepat dalam rangkaian menyusun fungsi dari tabel. Pada akhir subbab, pembaca sanggup membedakan memeriksa tabel keluaran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menyusun fungsi dari tabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa tabel keluaran dalam menyusun fungsi dari tabel</li>
    <li>Kerangka: kontraposisi setara implikasi, konvers terbalik arah; dimensi hitung terkait: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa tabel keluaran dipahami mengikuti pakem cabang Logika Matematika — tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Unsur istilah yang menyusunnya (memeriksa tabel keluaran) diurai lebih dulu, sebab kekeliruan pada menyusun fungsi dari tabel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa tabel keluaran bertumpu pada pakem cabang ini: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa tabel keluaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menyusun fungsi dari tabel diambil kasus yang memuat memeriksa tabel keluaran, lalu memeriksa tabel keluaran dikerjakan mengikuti pakem kevalidan berbeda dari kebenaran (sound vs valid) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa tabel keluaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa tabel keluaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menyusun fungsi dari tabel. Ruang subbab sebelumnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, memeriksa tabel keluaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal menyusun fungsi dari tabel untuk dipakai pada bab berikutnya, "Penyederhanaan dengan aljabar". Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan menyusun fungsi dari tabel dengan pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa tabel keluaran, kekeliruan khas pembaca adalah tertukar antara memeriksa tabel keluaran dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Penyederhanaan dengan aljabar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui memakai hukum ekuivalensi; Contoh dua minterm; Memeriksa hasil; Mencatat langkah. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan penyederhanaan dengan aljabar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Memakai hukum ekuivalensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memakai hukum ekuivalensi secara tepat dalam rangkaian penyederhanaan dengan aljabar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memakai hukum ekuivalensi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memakai hukum ekuivalensi dalam penyederhanaan dengan aljabar</li>
    <li>Kerangka: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran; dimensi hitung terkait: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memakai hukum ekuivalensi, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — memakai hukum ekuivalensi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di penyederhanaan dengan aljabar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memakai hukum ekuivalensi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memakai hukum ekuivalensi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang penyederhanaan dengan aljabar yang memuat memakai hukum ekuivalensi: diketahui dan ditanyakan ditulis lebih dulu, pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci diterapkan pada memakai hukum ekuivalensi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memakai hukum ekuivalensi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memakai hukum ekuivalensi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam penyederhanaan dengan aljabar. Ruang subbab berikutnya ("Contoh dua minterm") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, memakai hukum ekuivalensi meletakkan bekal bagi seluruh rangkaian penyederhanaan dengan aljabar. Ke depan, hasilnya diteruskan ke "Contoh dua minterm", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memakai hukum ekuivalensi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Contoh dua minterm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh dua minterm secara tepat dalam rangkaian penyederhanaan dengan aljabar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh dua minterm tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh dua minterm dalam penyederhanaan dengan aljabar</li>
    <li>Kerangka: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm; kerangka kerja terkait: induksi matematis: basis lalu langkah, dan rekursi Fibonacci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh dua minterm sebagaimana dirumuskan pakem cabang Logika Matematika: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Unsur istilah yang menyusunnya (contoh dua minterm) diurai lebih dulu, sebab kekeliruan pada penyederhanaan dengan aljabar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh dua minterm diringkas oleh pakem cabang berikut: induksi matematis: basis lalu langkah, dan rekursi Fibonacci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh dua minterm pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh dua minterm dari awal sampai akhir: rumusan soal, penerapan pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi pada contoh dua minterm, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh dua minterm yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh dua minterm dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam penyederhanaan dengan aljabar. Ruang subbab sebelumnya ("Memakai hukum ekuivalensi") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memakai hukum ekuivalensi" sebagai bekal masuk; tanpa bekal itu, contoh dua minterm kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem kevalidan berbeda dari kebenaran (sound vs valid); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh dua minterm sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian penyederhanaan dengan aljabar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam penyederhanaan dengan aljabar</li>
    <li>Kerangka: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; dimensi hitung terkait: induksi matematis: basis lalu langkah, dan rekursi Fibonacci</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Logika Matematika: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di penyederhanaan dengan aljabar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: kontraposisi setara implikasi, konvers terbalik arah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam penyederhanaan dengan aljabar. Ruang subbab sebelumnya ("Contoh dua minterm") dan subbab berikutnya ("Mencatat langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh dua minterm" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem kevalidan berbeda dari kebenaran (sound vs valid); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat langkah secara tepat dalam rangkaian penyederhanaan dengan aljabar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat langkah tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat langkah dalam penyederhanaan dengan aljabar</li>
    <li>Kerangka: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat; kerangka kerja terkait: induksi matematis: basis lalu langkah, dan rekursi Fibonacci</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat langkah, dibaca persis dalam pakem cabang Logika Matematika: induksi matematis: basis lalu langkah, dan rekursi Fibonacci. Istilah penyusunnya — mencatat langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam penyederhanaan dengan aljabar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: proposisi tertutup lawan kalimat terbuka berpredikat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang penyederhanaan dengan aljabar yang memuat mencatat langkah: diketahui dan ditanyakan ditulis lebih dulu, pakem tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran diterapkan pada mencatat langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat langkah diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam penyederhanaan dengan aljabar. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Menuliskan fungsi akhir") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, mencatat langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menuliskan fungsi akhir", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mencatat langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (proposisi tertutup lawan kalimat terbuka berpredikat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Menuliskan fungsi akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menuliskan fungsi akhir secara tepat dalam rangkaian penyederhanaan dengan aljabar. Pada akhir subbab, pembaca sanggup membedakan menuliskan fungsi akhir dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam penyederhanaan dengan aljabar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menuliskan fungsi akhir dalam penyederhanaan dengan aljabar</li>
    <li>Kerangka: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal; dimensi hitung terkait: kevalidan berbeda dari kebenaran (sound vs valid)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menuliskan fungsi akhir dipahami mengikuti pakem cabang Logika Matematika — konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Unsur istilah yang menyusunnya (menuliskan fungsi akhir) diurai lebih dulu, sebab kekeliruan pada penyederhanaan dengan aljabar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menuliskan fungsi akhir bertumpu pada pakem cabang ini: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menuliskan fungsi akhir dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi penyederhanaan dengan aljabar diambil kasus yang memuat menuliskan fungsi akhir, lalu menuliskan fungsi akhir dikerjakan mengikuti pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menuliskan fungsi akhir dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menuliskan fungsi akhir harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam penyederhanaan dengan aljabar. Ruang subbab sebelumnya ("Mencatat langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat langkah" sebagai bekal masuk; tanpa bekal itu, menuliskan fungsi akhir kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal penyederhanaan dengan aljabar untuk dipakai pada bab berikutnya, "Peta Karnaugh dua variabel". Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan penyederhanaan dengan aljabar dengan pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Peta Karnaugh dua variabel</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui kotak empat sel; Mengelompokkan satu pasang; Membaca hasil; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta Karnaugh dua variabel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kotak empat sel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kotak empat sel secara tepat dalam rangkaian peta Karnaugh dua variabel. Pada akhir subbab, pembaca sanggup membedakan kotak empat sel dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam peta Karnaugh dua variabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kotak empat sel dalam peta Karnaugh dua variabel</li>
    <li>Kerangka: induksi matematis: basis lalu langkah, dan rekursi Fibonacci; dimensi hitung terkait: kevalidan berbeda dari kebenaran (sound vs valid)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kotak empat sel dipahami mengikuti pakem cabang Logika Matematika — bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Istilah penyusunnya — kotak empat sel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta Karnaugh dua variabel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kotak empat sel bertumpu pada pakem cabang ini: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kotak empat sel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta Karnaugh dua variabel diambil kasus yang memuat kotak empat sel, lalu kotak empat sel dikerjakan mengikuti pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kotak empat sel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kotak empat sel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta Karnaugh dua variabel. Ruang subbab berikutnya ("Mengelompokkan satu pasang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kotak empat sel meletakkan bekal bagi seluruh rangkaian peta Karnaugh dua variabel. Ke depan, hasilnya diteruskan ke "Mengelompokkan satu pasang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan peta Karnaugh dua variabel dengan pakem hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kotak empat sel, kekeliruan khas pembaca adalah tertukar antara kotak empat sel dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mengelompokkan satu pasang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengelompokkan satu pasang secara tepat dalam rangkaian peta Karnaugh dua variabel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mengelompokkan satu pasang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mengelompokkan satu pasang dalam peta Karnaugh dua variabel</li>
    <li>Kerangka: kevalidan berbeda dari kebenaran (sound vs valid); kerangka kerja terkait: kevalidan berbeda dari kebenaran (sound vs valid)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mengelompokkan satu pasang, dibaca persis dalam pakem cabang Logika Matematika: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Istilah penyusunnya — mengelompokkan satu pasang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta Karnaugh dua variabel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kontraposisi setara implikasi, konvers terbalik arah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mengelompokkan satu pasang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mengelompokkan satu pasang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta Karnaugh dua variabel yang memuat mengelompokkan satu pasang: diketahui dan ditanyakan ditulis lebih dulu, pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci diterapkan pada mengelompokkan satu pasang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mengelompokkan satu pasang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mengelompokkan satu pasang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta Karnaugh dua variabel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Kotak empat sel") dan subbab berikutnya ("Membaca hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kotak empat sel" sebagai bekal masuk; tanpa bekal itu, mengelompokkan satu pasang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Membaca hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Membaca hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca hasil secara tepat dalam rangkaian peta Karnaugh dua variabel. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok membaca hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca hasil dalam peta Karnaugh dua variabel</li>
    <li>Kerangka: proposisi tertutup lawan kalimat terbuka berpredikat; dimensi hitung terkait: proposisi tertutup lawan kalimat terbuka berpredikat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membaca hasil sebagaimana dirumuskan pakem cabang Logika Matematika: proposisi tertutup lawan kalimat terbuka berpredikat. Istilah penyusunnya — membaca hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta Karnaugh dua variabel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membaca hasil diringkas oleh pakem cabang berikut: induksi matematis: basis lalu langkah, dan rekursi Fibonacci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi membaca hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus membaca hasil dari awal sampai akhir: rumusan soal, penerapan pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat pada membaca hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data membaca hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang membaca hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta Karnaugh dua variabel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mengelompokkan satu pasang") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mengelompokkan satu pasang" sebagai bekal masuk; tanpa bekal itu, membaca hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem kontraposisi setara implikasi, konvers terbalik arah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membaca hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian peta Karnaugh dua variabel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam peta Karnaugh dua variabel</li>
    <li>Kerangka: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; kerangka kerja terkait: proposisi tertutup lawan kalimat terbuka berpredikat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa dipahami mengikuti pakem cabang Logika Matematika — tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Istilah penyusunnya — memeriksa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta Karnaugh dua variabel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa bertumpu pada pakem cabang ini: proposisi tertutup lawan kalimat terbuka berpredikat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta Karnaugh dua variabel diambil kasus yang memuat memeriksa, lalu memeriksa dikerjakan mengikuti pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta Karnaugh dua variabel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Membaca hasil") dan subbab berikutnya ("Latihan menyusun bentuk normal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun bentuk normal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan peta Karnaugh dua variabel dengan pakem kontraposisi setara implikasi, konvers terbalik arah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun bentuk normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun bentuk normal secara tepat dalam rangkaian peta Karnaugh dua variabel. Pada akhir subbab, pembaca sanggup membedakan latihan menyusun bentuk normal dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam peta Karnaugh dua variabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun bentuk normal dalam peta Karnaugh dua variabel</li>
    <li>Kerangka: kontraposisi setara implikasi, konvers terbalik arah; dimensi hitung terkait: proposisi tertutup lawan kalimat terbuka berpredikat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menyusun bentuk normal, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Istilah penyusunnya — latihan menyusun bentuk normal — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta Karnaugh dua variabel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kontraposisi setara implikasi, konvers terbalik arah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menyusun bentuk normal.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menyusun bentuk normal, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta Karnaugh dua variabel yang memuat latihan menyusun bentuk normal: diketahui dan ditanyakan ditulis lebih dulu, pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal diterapkan pada latihan menyusun bentuk normal baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menyusun bentuk normal diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menyusun bentuk normal, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta Karnaugh dua variabel. Ruang subbab sebelumnya ("Memeriksa") dan subbab berikutnya ("Memeriksa tabel keluaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, latihan menyusun bentuk normal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa tabel keluaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem proposisi tertutup lawan kalimat terbuka berpredikat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menyusun bentuk normal ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kontraposisi setara implikasi, konvers terbalik arah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa tabel keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa tabel keluaran secara tepat dalam rangkaian peta Karnaugh dua variabel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa tabel keluaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa tabel keluaran dalam peta Karnaugh dua variabel</li>
    <li>Kerangka: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran; kerangka kerja terkait: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa tabel keluaran dipahami mengikuti pakem cabang Logika Matematika — tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Istilah penyusunnya — memeriksa tabel keluaran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta Karnaugh dua variabel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa tabel keluaran bertumpu pada pakem cabang ini: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa tabel keluaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta Karnaugh dua variabel diambil kasus yang memuat memeriksa tabel keluaran, lalu memeriksa tabel keluaran dikerjakan mengikuti pakem proposisi tertutup lawan kalimat terbuka berpredikat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa tabel keluaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa tabel keluaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta Karnaugh dua variabel. Ruang subbab sebelumnya ("Latihan menyusun bentuk normal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun bentuk normal" sebagai bekal masuk; tanpa bekal itu, memeriksa tabel keluaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta Karnaugh dua variabel untuk dipakai pada bab berikutnya, "Peta Karnaugh tiga variabel". Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan peta Karnaugh dua variabel dengan pakem kevalidan berbeda dari kebenaran (sound vs valid); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Peta Karnaugh tiga variabel</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui kotak delapan sel; Mengelompokkan dua sel bersebelahan; Membaca hasil; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta Karnaugh tiga variabel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kotak delapan sel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kotak delapan sel secara tepat dalam rangkaian peta Karnaugh tiga variabel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kotak delapan sel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kotak delapan sel dalam peta Karnaugh tiga variabel</li>
    <li>Kerangka: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm; dimensi hitung terkait: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kotak delapan sel, dibaca persis dalam pakem cabang Logika Matematika: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi. Unsur istilah yang menyusunnya (kotak delapan sel) diurai lebih dulu, sebab kekeliruan pada peta Karnaugh tiga variabel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: induksi matematis: basis lalu langkah, dan rekursi Fibonacci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kotak delapan sel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kotak delapan sel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta Karnaugh tiga variabel yang memuat kotak delapan sel: diketahui dan ditanyakan ditulis lebih dulu, pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi diterapkan pada kotak delapan sel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kotak delapan sel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kotak delapan sel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta Karnaugh tiga variabel dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mengelompokkan dua sel bersebelahan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kotak delapan sel meletakkan bekal bagi seluruh rangkaian peta Karnaugh tiga variabel. Ke depan, hasilnya diteruskan ke "Mengelompokkan dua sel bersebelahan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mengelompokkan dua sel bersebelahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengelompokkan dua sel bersebelahan secara tepat dalam rangkaian peta Karnaugh tiga variabel. Pada akhir subbab, pembaca sanggup membedakan mengelompokkan dua sel bersebelahan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam peta Karnaugh tiga variabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mengelompokkan dua sel bersebelahan dalam peta Karnaugh tiga variabel</li>
    <li>Kerangka: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; kerangka kerja terkait: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mengelompokkan dua sel bersebelahan dipahami mengikuti pakem cabang Logika Matematika — modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat. Unsur istilah yang menyusunnya (mengelompokkan dua sel bersebelahan) diurai lebih dulu, sebab kekeliruan pada peta Karnaugh tiga variabel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mengelompokkan dua sel bersebelahan bertumpu pada pakem cabang ini: kevalidan berbeda dari kebenaran (sound vs valid). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mengelompokkan dua sel bersebelahan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta Karnaugh tiga variabel diambil kasus yang memuat mengelompokkan dua sel bersebelahan, lalu mengelompokkan dua sel bersebelahan dikerjakan mengikuti pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mengelompokkan dua sel bersebelahan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mengelompokkan dua sel bersebelahan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta Karnaugh tiga variabel. Ruang subbab sebelumnya ("Kotak delapan sel") dan subbab berikutnya ("Membaca hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kotak delapan sel" sebagai bekal masuk; tanpa bekal itu, mengelompokkan dua sel bersebelahan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Membaca hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan peta Karnaugh tiga variabel dengan pakem kontraposisi setara implikasi, konvers terbalik arah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Membaca hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca hasil secara tepat dalam rangkaian peta Karnaugh tiga variabel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil membaca hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca hasil dalam peta Karnaugh tiga variabel</li>
    <li>Kerangka: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat; dimensi hitung terkait: kontraposisi setara implikasi, konvers terbalik arah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membaca hasil sebagaimana dirumuskan pakem cabang Logika Matematika: kontraposisi setara implikasi, konvers terbalik arah. Unsur istilah yang menyusunnya (membaca hasil) diurai lebih dulu, sebab kekeliruan pada peta Karnaugh tiga variabel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membaca hasil diringkas oleh pakem cabang berikut: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi membaca hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus membaca hasil dari awal sampai akhir: rumusan soal, penerapan pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal pada membaca hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data membaca hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang membaca hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta Karnaugh tiga variabel. Ruang subbab sebelumnya ("Mengelompokkan dua sel bersebelahan") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mengelompokkan dua sel bersebelahan" sebagai bekal masuk; tanpa bekal itu, membaca hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membaca hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian peta Karnaugh tiga variabel. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam peta Karnaugh tiga variabel</li>
    <li>Kerangka: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal; kerangka kerja terkait: kontraposisi setara implikasi, konvers terbalik arah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa dipahami mengikuti pakem cabang Logika Matematika — induksi matematis: basis lalu langkah, dan rekursi Fibonacci. Pembaca dikenalkan pada kosakata pokoknya — memeriksa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta Karnaugh tiga variabel, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa bertumpu pada pakem cabang ini: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta Karnaugh tiga variabel diambil kasus yang memuat memeriksa, lalu memeriksa dikerjakan mengikuti pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta Karnaugh tiga variabel. Ruang subbab sebelumnya ("Membaca hasil") dan subbab berikutnya ("Memeriksa tabel keluaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa tabel keluaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan peta Karnaugh tiga variabel dengan pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa tabel keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa tabel keluaran secara tepat dalam rangkaian peta Karnaugh tiga variabel. Pada akhir subbab, pembaca sanggup membedakan memeriksa tabel keluaran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam peta Karnaugh tiga variabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa tabel keluaran dalam peta Karnaugh tiga variabel</li>
    <li>Kerangka: induksi matematis: basis lalu langkah, dan rekursi Fibonacci; dimensi hitung terkait: kontraposisi setara implikasi, konvers terbalik arah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa tabel keluaran, dibaca persis dalam pakem cabang Logika Matematika: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Pembaca dikenalkan pada kosakata pokoknya — memeriksa tabel keluaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta Karnaugh tiga variabel, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa tabel keluaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa tabel keluaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta Karnaugh tiga variabel yang memuat memeriksa tabel keluaran: diketahui dan ditanyakan ditulis lebih dulu, pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat diterapkan pada memeriksa tabel keluaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa tabel keluaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa tabel keluaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta Karnaugh tiga variabel. Ruang subbab sebelumnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, memeriksa tabel keluaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta Karnaugh tiga variabel untuk dipakai pada bab berikutnya, "Gerbang logika dasar". Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa tabel keluaran ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Gerbang logika dasar</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui gerbang dan; Gerbang atau; Gerbang bukan; Contoh rangkaian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gerbang logika dasar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Gerbang dan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gerbang dan secara tepat dalam rangkaian gerbang logika dasar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gerbang dan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok gerbang dan dalam gerbang logika dasar</li>
    <li>Kerangka: kevalidan berbeda dari kebenaran (sound vs valid); dimensi hitung terkait: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gerbang dan, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Unsur istilah yang menyusunnya (gerbang dan) diurai lebih dulu, sebab kekeliruan pada gerbang logika dasar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: induksi matematis: basis lalu langkah, dan rekursi Fibonacci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gerbang dan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gerbang dan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gerbang logika dasar yang memuat gerbang dan: diketahui dan ditanyakan ditulis lebih dulu, pakem kevalidan berbeda dari kebenaran (sound vs valid) diterapkan pada gerbang dan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gerbang dan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gerbang dan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gerbang logika dasar. Ruang subbab berikutnya ("Gerbang atau") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gerbang dan meletakkan bekal bagi seluruh rangkaian gerbang logika dasar. Ke depan, hasilnya diteruskan ke "Gerbang atau", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Gerbang atau</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gerbang atau secara tepat dalam rangkaian gerbang logika dasar. Pada akhir subbab, pembaca sanggup membedakan gerbang atau dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gerbang logika dasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok gerbang atau dalam gerbang logika dasar</li>
    <li>Kerangka: proposisi tertutup lawan kalimat terbuka berpredikat; kerangka kerja terkait: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gerbang atau, dibaca persis dalam pakem cabang Logika Matematika: proposisi tertutup lawan kalimat terbuka berpredikat. Pembaca dikenalkan pada kosakata pokoknya — gerbang atau — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gerbang logika dasar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gerbang atau.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gerbang atau, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gerbang logika dasar yang memuat gerbang atau: diketahui dan ditanyakan ditulis lebih dulu, pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat diterapkan pada gerbang atau baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gerbang atau diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gerbang atau, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gerbang logika dasar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Gerbang dan") dan subbab berikutnya ("Gerbang bukan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Gerbang dan" sebagai bekal masuk; tanpa bekal itu, gerbang atau kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Gerbang bukan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem kontraposisi setara implikasi, konvers terbalik arah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Gerbang bukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gerbang bukan secara tepat dalam rangkaian gerbang logika dasar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gerbang bukan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok gerbang bukan dalam gerbang logika dasar</li>
    <li>Kerangka: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; dimensi hitung terkait: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gerbang bukan sebagaimana dirumuskan pakem cabang Logika Matematika: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Istilah penyusunnya — gerbang bukan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gerbang logika dasar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gerbang bukan diringkas oleh pakem cabang berikut: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gerbang bukan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gerbang bukan dari awal sampai akhir: rumusan soal, penerapan pakem tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran pada gerbang bukan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gerbang bukan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gerbang bukan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gerbang logika dasar. Ruang subbab sebelumnya ("Gerbang atau") dan subbab berikutnya ("Contoh rangkaian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Gerbang atau" sebagai bekal masuk; tanpa bekal itu, gerbang bukan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh rangkaian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem proposisi tertutup lawan kalimat terbuka berpredikat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gerbang bukan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Contoh rangkaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh rangkaian secara tepat dalam rangkaian gerbang logika dasar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh rangkaian dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh rangkaian dalam gerbang logika dasar</li>
    <li>Kerangka: kontraposisi setara implikasi, konvers terbalik arah; kerangka kerja terkait: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh rangkaian dipahami mengikuti pakem cabang Logika Matematika — bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Unsur istilah yang menyusunnya (contoh rangkaian) diurai lebih dulu, sebab kekeliruan pada gerbang logika dasar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh rangkaian bertumpu pada pakem cabang ini: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh rangkaian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gerbang logika dasar diambil kasus yang memuat contoh rangkaian, lalu contoh rangkaian dikerjakan mengikuti pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh rangkaian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh rangkaian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gerbang logika dasar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Gerbang bukan") dan subbab berikutnya ("Menuliskan fungsi akhir") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Gerbang bukan" sebagai bekal masuk; tanpa bekal itu, contoh rangkaian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menuliskan fungsi akhir", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan gerbang logika dasar dengan pakem proposisi tertutup lawan kalimat terbuka berpredikat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Menuliskan fungsi akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menuliskan fungsi akhir secara tepat dalam rangkaian gerbang logika dasar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menuliskan fungsi akhir dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menuliskan fungsi akhir dalam gerbang logika dasar</li>
    <li>Kerangka: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran; dimensi hitung terkait: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menuliskan fungsi akhir, dibaca persis dalam pakem cabang Logika Matematika: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Unsur istilah yang menyusunnya (menuliskan fungsi akhir) diurai lebih dulu, sebab kekeliruan pada gerbang logika dasar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menuliskan fungsi akhir.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menuliskan fungsi akhir, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gerbang logika dasar yang memuat menuliskan fungsi akhir: diketahui dan ditanyakan ditulis lebih dulu, pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal diterapkan pada menuliskan fungsi akhir baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menuliskan fungsi akhir diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menuliskan fungsi akhir, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gerbang logika dasar. Ruang subbab sebelumnya ("Contoh rangkaian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh rangkaian" sebagai bekal masuk; tanpa bekal itu, menuliskan fungsi akhir kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gerbang logika dasar untuk dipakai pada bab berikutnya, "Rangkaian dari bentuk normal". Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem proposisi tertutup lawan kalimat terbuka berpredikat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Rangkaian dari bentuk normal</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui menyusun gerbang; Contoh dua minterm; Memeriksa keluaran; Menilai efisiensi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan rangkaian dari bentuk normal sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Menyusun gerbang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun gerbang secara tepat dalam rangkaian rangkaian dari bentuk normal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyusun gerbang dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun gerbang dalam rangkaian dari bentuk normal</li>
    <li>Kerangka: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm; dimensi hitung terkait: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyusun gerbang sebagaimana dirumuskan pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — menyusun gerbang — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di rangkaian dari bentuk normal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyusun gerbang diringkas oleh pakem cabang berikut: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyusun gerbang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyusun gerbang dari awal sampai akhir: rumusan soal, penerapan pakem kevalidan berbeda dari kebenaran (sound vs valid) pada menyusun gerbang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyusun gerbang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyusun gerbang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini rangkaian dari bentuk normal dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh dua minterm") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, menyusun gerbang meletakkan bekal bagi seluruh rangkaian rangkaian dari bentuk normal. Ke depan, hasilnya diteruskan ke "Contoh dua minterm", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem proposisi tertutup lawan kalimat terbuka berpredikat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyusun gerbang sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyusun gerbang rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam rangkaian dari bentuk normal. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Contoh dua minterm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh dua minterm secara tepat dalam rangkaian rangkaian dari bentuk normal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh dua minterm — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh dua minterm dalam rangkaian dari bentuk normal</li>
    <li>Kerangka: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; kerangka kerja terkait: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh dua minterm sebagaimana dirumuskan pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Unsur istilah yang menyusunnya (contoh dua minterm) diurai lebih dulu, sebab kekeliruan pada rangkaian dari bentuk normal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh dua minterm diringkas oleh pakem cabang berikut: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh dua minterm pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh dua minterm dari awal sampai akhir: rumusan soal, penerapan pakem kevalidan berbeda dari kebenaran (sound vs valid) pada contoh dua minterm, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh dua minterm yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh dua minterm dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini rangkaian dari bentuk normal dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyusun gerbang") dan subbab berikutnya ("Memeriksa keluaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun gerbang" sebagai bekal masuk; tanpa bekal itu, contoh dua minterm kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa keluaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh dua minterm sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh dua minterm rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam rangkaian dari bentuk normal. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa keluaran secara tepat dalam rangkaian rangkaian dari bentuk normal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa keluaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa keluaran dalam rangkaian dari bentuk normal</li>
    <li>Kerangka: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat; dimensi hitung terkait: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa keluaran sebagaimana dirumuskan pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — memeriksa keluaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di rangkaian dari bentuk normal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa keluaran diringkas oleh pakem cabang berikut: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa keluaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa keluaran dari awal sampai akhir: rumusan soal, penerapan pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi pada memeriksa keluaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa keluaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa keluaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam rangkaian dari bentuk normal. Ruang subbab sebelumnya ("Contoh dua minterm") dan subbab berikutnya ("Menilai efisiensi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh dua minterm" sebagai bekal masuk; tanpa bekal itu, memeriksa keluaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menilai efisiensi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem kevalidan berbeda dari kebenaran (sound vs valid); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa keluaran sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa keluaran rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam rangkaian dari bentuk normal. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Menilai efisiensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menilai efisiensi secara tepat dalam rangkaian rangkaian dari bentuk normal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menilai efisiensi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menilai efisiensi dalam rangkaian dari bentuk normal</li>
    <li>Kerangka: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal; kerangka kerja terkait: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menilai efisiensi, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Istilah penyusunnya — menilai efisiensi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam rangkaian dari bentuk normal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menilai efisiensi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menilai efisiensi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang rangkaian dari bentuk normal yang memuat menilai efisiensi: diketahui dan ditanyakan ditulis lebih dulu, pakem kevalidan berbeda dari kebenaran (sound vs valid) diterapkan pada menilai efisiensi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menilai efisiensi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menilai efisiensi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini rangkaian dari bentuk normal dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa keluaran") dan subbab berikutnya ("Latihan menyusun bentuk normal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa keluaran" sebagai bekal masuk; tanpa bekal itu, menilai efisiensi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun bentuk normal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun bentuk normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun bentuk normal secara tepat dalam rangkaian rangkaian dari bentuk normal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menyusun bentuk normal dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun bentuk normal dalam rangkaian dari bentuk normal</li>
    <li>Kerangka: induksi matematis: basis lalu langkah, dan rekursi Fibonacci; dimensi hitung terkait: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menyusun bentuk normal, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Unsur istilah yang menyusunnya (latihan menyusun bentuk normal) diurai lebih dulu, sebab kekeliruan pada rangkaian dari bentuk normal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menyusun bentuk normal.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menyusun bentuk normal, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang rangkaian dari bentuk normal yang memuat latihan menyusun bentuk normal: diketahui dan ditanyakan ditulis lebih dulu, pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi diterapkan pada latihan menyusun bentuk normal baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menyusun bentuk normal diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menyusun bentuk normal, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam rangkaian dari bentuk normal. Ruang subbab sebelumnya ("Menilai efisiensi") dan subbab berikutnya ("Memeriksa tabel keluaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menilai efisiensi" sebagai bekal masuk; tanpa bekal itu, latihan menyusun bentuk normal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa tabel keluaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menyusun bentuk normal ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa tabel keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa tabel keluaran secara tepat dalam rangkaian rangkaian dari bentuk normal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa tabel keluaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa tabel keluaran dalam rangkaian dari bentuk normal</li>
    <li>Kerangka: kevalidan berbeda dari kebenaran (sound vs valid); kerangka kerja terkait: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa tabel keluaran, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Istilah penyusunnya — memeriksa tabel keluaran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam rangkaian dari bentuk normal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa tabel keluaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa tabel keluaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang rangkaian dari bentuk normal yang memuat memeriksa tabel keluaran: diketahui dan ditanyakan ditulis lebih dulu, pakem proposisi tertutup lawan kalimat terbuka berpredikat diterapkan pada memeriksa tabel keluaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa tabel keluaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa tabel keluaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam rangkaian dari bentuk normal. Ruang subbab sebelumnya ("Latihan menyusun bentuk normal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun bentuk normal" sebagai bekal masuk; tanpa bekal itu, memeriksa tabel keluaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal rangkaian dari bentuk normal untuk dipakai pada bab berikutnya, "Fungsi Boolean dalam komputer". Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem kontraposisi setara implikasi, konvers terbalik arah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Fungsi Boolean dalam komputer</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui bit dan gerbang; Contoh penjumlah sederhana; Memeriksa tabel; Menilai peran. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan fungsi Boolean dalam komputer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bit dan gerbang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bit dan gerbang secara tepat dalam rangkaian fungsi Boolean dalam komputer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gerbang dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok gerbang dalam fungsi Boolean dalam komputer</li>
    <li>Kerangka: proposisi tertutup lawan kalimat terbuka berpredikat; dimensi hitung terkait: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bit dan gerbang, dibaca persis dalam pakem cabang Logika Matematika: kontraposisi setara implikasi, konvers terbalik arah. Istilah penyusunnya — gerbang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fungsi Boolean dalam komputer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: induksi matematis: basis lalu langkah, dan rekursi Fibonacci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bit dan gerbang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bit dan gerbang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fungsi Boolean dalam komputer yang memuat gerbang: diketahui dan ditanyakan ditulis lebih dulu, pakem proposisi tertutup lawan kalimat terbuka berpredikat diterapkan pada bit dan gerbang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gerbang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bit dan gerbang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fungsi Boolean dalam komputer. Ruang subbab berikutnya ("Contoh penjumlah sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bit dan gerbang meletakkan bekal bagi seluruh rangkaian fungsi Boolean dalam komputer. Ke depan, hasilnya diteruskan ke "Contoh penjumlah sederhana", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Contoh penjumlah sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh penjumlah sederhana secara tepat dalam rangkaian fungsi Boolean dalam komputer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh penjumlah sederhana tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh penjumlah sederhana dalam fungsi Boolean dalam komputer</li>
    <li>Kerangka: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; kerangka kerja terkait: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh penjumlah sederhana, dibaca persis dalam pakem cabang Logika Matematika: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Pembaca dikenalkan pada kosakata pokoknya — contoh penjumlah sederhana — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fungsi Boolean dalam komputer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kontraposisi setara implikasi, konvers terbalik arah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh penjumlah sederhana.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh penjumlah sederhana, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fungsi Boolean dalam komputer yang memuat contoh penjumlah sederhana: diketahui dan ditanyakan ditulis lebih dulu, pakem tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran diterapkan pada contoh penjumlah sederhana baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh penjumlah sederhana diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh penjumlah sederhana, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fungsi Boolean dalam komputer. Ruang subbab sebelumnya ("Bit dan gerbang") dan subbab berikutnya ("Memeriksa tabel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bit dan gerbang" sebagai bekal masuk; tanpa bekal itu, contoh penjumlah sederhana kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa tabel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa tabel secara tepat dalam rangkaian fungsi Boolean dalam komputer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa tabel tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa tabel dalam fungsi Boolean dalam komputer</li>
    <li>Kerangka: kontraposisi setara implikasi, konvers terbalik arah; dimensi hitung terkait: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa tabel dipahami mengikuti pakem cabang Logika Matematika — tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Pembaca dikenalkan pada kosakata pokoknya — memeriksa tabel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fungsi Boolean dalam komputer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa tabel bertumpu pada pakem cabang ini: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa tabel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fungsi Boolean dalam komputer diambil kasus yang memuat memeriksa tabel, lalu memeriksa tabel dikerjakan mengikuti pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa tabel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa tabel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fungsi Boolean dalam komputer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh penjumlah sederhana") dan subbab berikutnya ("Menilai peran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh penjumlah sederhana" sebagai bekal masuk; tanpa bekal itu, memeriksa tabel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menilai peran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan fungsi Boolean dalam komputer dengan pakem kontraposisi setara implikasi, konvers terbalik arah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa tabel, kekeliruan khas pembaca adalah tertukar antara memeriksa tabel dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Menilai peran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menilai peran secara tepat dalam rangkaian fungsi Boolean dalam komputer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menilai peran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menilai peran dalam fungsi Boolean dalam komputer</li>
    <li>Kerangka: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran; kerangka kerja terkait: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menilai peran dipahami mengikuti pakem cabang Logika Matematika — bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Pembaca dikenalkan pada kosakata pokoknya — menilai peran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fungsi Boolean dalam komputer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menilai peran bertumpu pada pakem cabang ini: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menilai peran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fungsi Boolean dalam komputer diambil kasus yang memuat menilai peran, lalu menilai peran dikerjakan mengikuti pakem tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menilai peran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menilai peran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fungsi Boolean dalam komputer. Ruang subbab sebelumnya ("Memeriksa tabel") dan subbab berikutnya ("Memeriksa tabel keluaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa tabel" sebagai bekal masuk; tanpa bekal itu, menilai peran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa tabel keluaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan fungsi Boolean dalam komputer dengan pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menilai peran, kekeliruan khas pembaca adalah tertukar antara menilai peran dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa tabel keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa tabel keluaran secara tepat dalam rangkaian fungsi Boolean dalam komputer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa tabel keluaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa tabel keluaran dalam fungsi Boolean dalam komputer</li>
    <li>Kerangka: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm; dimensi hitung terkait: induksi matematis: basis lalu langkah, dan rekursi Fibonacci</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa tabel keluaran, dibaca persis dalam pakem cabang Logika Matematika: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Pembaca dikenalkan pada kosakata pokoknya — memeriksa tabel keluaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fungsi Boolean dalam komputer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa tabel keluaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa tabel keluaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fungsi Boolean dalam komputer yang memuat memeriksa tabel keluaran: diketahui dan ditanyakan ditulis lebih dulu, pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci diterapkan pada memeriksa tabel keluaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa tabel keluaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa tabel keluaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fungsi Boolean dalam komputer. Ruang subbab sebelumnya ("Menilai peran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menilai peran" sebagai bekal masuk; tanpa bekal itu, memeriksa tabel keluaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal fungsi Boolean dalam komputer untuk dipakai pada bab berikutnya, "Kesalahan umum bentuk normal". Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem kontraposisi setara implikasi, konvers terbalik arah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa tabel keluaran ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan umum bentuk normal</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui lupa negasi; Salah memilih baris; Tidak menyederhanakan; Cara memperbaiki. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kesalahan umum bentuk normal sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Lupa negasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lupa negasi secara tepat dalam rangkaian kesalahan umum bentuk normal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil lupa negasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok lupa negasi dalam kesalahan umum bentuk normal</li>
    <li>Kerangka: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; dimensi hitung terkait: induksi matematis: basis lalu langkah, dan rekursi Fibonacci</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: lupa negasi dipahami mengikuti pakem cabang Logika Matematika — hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Istilah penyusunnya — lupa negasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum bentuk normal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada lupa negasi bertumpu pada pakem cabang ini: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal lupa negasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum bentuk normal diambil kasus yang memuat lupa negasi, lalu lupa negasi dikerjakan mengikuti pakem kontraposisi setara implikasi, konvers terbalik arah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data lupa negasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga lupa negasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum bentuk normal. Ruang subbab berikutnya ("Salah memilih baris") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, lupa negasi meletakkan bekal bagi seluruh rangkaian kesalahan umum bentuk normal. Ke depan, hasilnya diteruskan ke "Salah memilih baris", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan kesalahan umum bentuk normal dengan pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah memilih baris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan salah memilih baris secara tepat dalam rangkaian kesalahan umum bentuk normal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai salah memilih baris — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah memilih baris dalam kesalahan umum bentuk normal</li>
    <li>Kerangka: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat; kerangka kerja terkait: induksi matematis: basis lalu langkah, dan rekursi Fibonacci</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah salah memilih baris, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — salah memilih baris — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum bentuk normal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: induksi matematis: basis lalu langkah, dan rekursi Fibonacci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks salah memilih baris.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada salah memilih baris, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum bentuk normal yang memuat salah memilih baris: diketahui dan ditanyakan ditulis lebih dulu, pakem kontraposisi setara implikasi, konvers terbalik arah diterapkan pada salah memilih baris baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada salah memilih baris diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada salah memilih baris, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum bentuk normal. Ruang subbab sebelumnya ("Lupa negasi") dan subbab berikutnya ("Tidak menyederhanakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Lupa negasi" sebagai bekal masuk; tanpa bekal itu, salah memilih baris kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Tidak menyederhanakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Tidak menyederhanakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tidak menyederhanakan secara tepat dalam rangkaian kesalahan umum bentuk normal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tidak menyederhanakan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok tidak menyederhanakan dalam kesalahan umum bentuk normal</li>
    <li>Kerangka: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal; dimensi hitung terkait: kevalidan berbeda dari kebenaran (sound vs valid)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tidak menyederhanakan sebagaimana dirumuskan pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — tidak menyederhanakan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum bentuk normal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tidak menyederhanakan diringkas oleh pakem cabang berikut: kevalidan berbeda dari kebenaran (sound vs valid). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tidak menyederhanakan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tidak menyederhanakan dari awal sampai akhir: rumusan soal, penerapan pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi pada tidak menyederhanakan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tidak menyederhanakan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tidak menyederhanakan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum bentuk normal. Ruang subbab sebelumnya ("Salah memilih baris") dan subbab berikutnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah memilih baris" sebagai bekal masuk; tanpa bekal itu, tidak menyederhanakan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Cara memperbaiki", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tidak menyederhanakan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tidak menyederhanakan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kesalahan umum bentuk normal. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kevalidan berbeda dari kebenaran (sound vs valid), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara memperbaiki secara tepat dalam rangkaian kesalahan umum bentuk normal. Pada akhir subbab, pembaca sanggup membedakan cara memperbaiki dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan umum bentuk normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok cara memperbaiki dalam kesalahan umum bentuk normal</li>
    <li>Kerangka: induksi matematis: basis lalu langkah, dan rekursi Fibonacci; kerangka kerja terkait: kevalidan berbeda dari kebenaran (sound vs valid)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cara memperbaiki dipahami mengikuti pakem cabang Logika Matematika — hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Istilah penyusunnya — cara memperbaiki — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum bentuk normal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cara memperbaiki bertumpu pada pakem cabang ini: kontraposisi setara implikasi, konvers terbalik arah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cara memperbaiki dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum bentuk normal diambil kasus yang memuat cara memperbaiki, lalu cara memperbaiki dikerjakan mengikuti pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cara memperbaiki dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cara memperbaiki harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum bentuk normal. Ruang subbab sebelumnya ("Tidak menyederhanakan") dan subbab berikutnya ("Menuliskan fungsi akhir") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Tidak menyederhanakan" sebagai bekal masuk; tanpa bekal itu, cara memperbaiki kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menuliskan fungsi akhir", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan kesalahan umum bentuk normal dengan pakem kevalidan berbeda dari kebenaran (sound vs valid); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Menuliskan fungsi akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menuliskan fungsi akhir secara tepat dalam rangkaian kesalahan umum bentuk normal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menuliskan fungsi akhir — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menuliskan fungsi akhir dalam kesalahan umum bentuk normal</li>
    <li>Kerangka: kevalidan berbeda dari kebenaran (sound vs valid); dimensi hitung terkait: kevalidan berbeda dari kebenaran (sound vs valid)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menuliskan fungsi akhir sebagaimana dirumuskan pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Unsur istilah yang menyusunnya (menuliskan fungsi akhir) diurai lebih dulu, sebab kekeliruan pada kesalahan umum bentuk normal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menuliskan fungsi akhir diringkas oleh pakem cabang berikut: induksi matematis: basis lalu langkah, dan rekursi Fibonacci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menuliskan fungsi akhir pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menuliskan fungsi akhir dari awal sampai akhir: rumusan soal, penerapan pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal pada menuliskan fungsi akhir, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menuliskan fungsi akhir yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menuliskan fungsi akhir dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum bentuk normal. Ruang subbab sebelumnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Cara memperbaiki" sebagai bekal masuk; tanpa bekal itu, menuliskan fungsi akhir kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kesalahan umum bentuk normal untuk dipakai pada bab berikutnya, "Latihan bentuk normal". Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menuliskan fungsi akhir sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan bentuk normal</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui soal dua atom; Soal tiga atom; Soal penyederhanaan; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan bentuk normal sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal dua atom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal dua atom secara tepat dalam rangkaian latihan bentuk normal. Pada akhir subbab, pembaca sanggup membedakan soal dua atom dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan bentuk normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal dua atom dalam latihan bentuk normal</li>
    <li>Kerangka: proposisi tertutup lawan kalimat terbuka berpredikat; dimensi hitung terkait: proposisi tertutup lawan kalimat terbuka berpredikat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal dua atom, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — soal dua atom — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan bentuk normal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal dua atom.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal dua atom, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan bentuk normal yang memuat soal dua atom: diketahui dan ditanyakan ditulis lebih dulu, pakem kevalidan berbeda dari kebenaran (sound vs valid) diterapkan pada soal dua atom baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal dua atom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal dua atom, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan bentuk normal. Ruang subbab berikutnya ("Soal tiga atom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal dua atom meletakkan bekal bagi seluruh rangkaian latihan bentuk normal. Ke depan, hasilnya diteruskan ke "Soal tiga atom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada soal dua atom ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Soal tiga atom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal tiga atom secara tepat dalam rangkaian latihan bentuk normal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal tiga atom dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal tiga atom dalam latihan bentuk normal</li>
    <li>Kerangka: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; kerangka kerja terkait: proposisi tertutup lawan kalimat terbuka berpredikat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal tiga atom, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Unsur istilah yang menyusunnya (soal tiga atom) diurai lebih dulu, sebab kekeliruan pada latihan bentuk normal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal tiga atom.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal tiga atom, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan bentuk normal yang memuat soal tiga atom: diketahui dan ditanyakan ditulis lebih dulu, pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal diterapkan pada soal tiga atom baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal tiga atom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal tiga atom, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan bentuk normal. Ruang subbab sebelumnya ("Soal dua atom") dan subbab berikutnya ("Soal penyederhanaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal dua atom" sebagai bekal masuk; tanpa bekal itu, soal tiga atom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal penyederhanaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem kevalidan berbeda dari kebenaran (sound vs valid) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Soal penyederhanaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal penyederhanaan secara tepat dalam rangkaian latihan bentuk normal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal penyederhanaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal penyederhanaan dalam latihan bentuk normal</li>
    <li>Kerangka: kontraposisi setara implikasi, konvers terbalik arah; dimensi hitung terkait: proposisi tertutup lawan kalimat terbuka berpredikat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal penyederhanaan dipahami mengikuti pakem cabang Logika Matematika — hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — soal penyederhanaan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan bentuk normal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal penyederhanaan bertumpu pada pakem cabang ini: induksi matematis: basis lalu langkah, dan rekursi Fibonacci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal penyederhanaan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan bentuk normal diambil kasus yang memuat soal penyederhanaan, lalu soal penyederhanaan dikerjakan mengikuti pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal penyederhanaan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal penyederhanaan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan bentuk normal. Ruang subbab sebelumnya ("Soal tiga atom") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal tiga atom" sebagai bekal masuk; tanpa bekal itu, soal penyederhanaan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan latihan bentuk normal dengan pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan bentuk normal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pembahasan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan bentuk normal</li>
    <li>Kerangka: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran; kerangka kerja terkait: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pembahasan sebagaimana dirumuskan pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Unsur istilah yang menyusunnya (pembahasan) diurai lebih dulu, sebab kekeliruan pada latihan bentuk normal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pembahasan diringkas oleh pakem cabang berikut: kevalidan berbeda dari kebenaran (sound vs valid). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pembahasan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pembahasan dari awal sampai akhir: rumusan soal, penerapan pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci pada pembahasan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pembahasan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pembahasan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan bentuk normal. Ruang subbab sebelumnya ("Soal penyederhanaan") dan subbab berikutnya ("Latihan menyusun bentuk normal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal penyederhanaan" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun bentuk normal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pembahasan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun bentuk normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun bentuk normal secara tepat dalam rangkaian latihan bentuk normal. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menyusun bentuk normal tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun bentuk normal dalam latihan bentuk normal</li>
    <li>Kerangka: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm; dimensi hitung terkait: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menyusun bentuk normal dipahami mengikuti pakem cabang Logika Matematika — hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Pembaca dikenalkan pada kosakata pokoknya — latihan menyusun bentuk normal — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan bentuk normal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menyusun bentuk normal bertumpu pada pakem cabang ini: kevalidan berbeda dari kebenaran (sound vs valid). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menyusun bentuk normal dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan bentuk normal diambil kasus yang memuat latihan menyusun bentuk normal, lalu latihan menyusun bentuk normal dikerjakan mengikuti pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menyusun bentuk normal dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menyusun bentuk normal harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan bentuk normal dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pembahasan") dan subbab berikutnya ("Memeriksa tabel keluaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, latihan menyusun bentuk normal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa tabel keluaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan latihan bentuk normal dengan pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menyusun bentuk normal, kekeliruan khas pembaca adalah tertukar antara latihan menyusun bentuk normal dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa tabel keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa tabel keluaran secara tepat dalam rangkaian latihan bentuk normal. Pada akhir subbab, pembaca sanggup membedakan memeriksa tabel keluaran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan bentuk normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa tabel keluaran dalam latihan bentuk normal</li>
    <li>Kerangka: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; kerangka kerja terkait: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa tabel keluaran, dibaca persis dalam pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Istilah penyusunnya — memeriksa tabel keluaran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan bentuk normal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa tabel keluaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa tabel keluaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan bentuk normal yang memuat memeriksa tabel keluaran: diketahui dan ditanyakan ditulis lebih dulu, pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi diterapkan pada memeriksa tabel keluaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa tabel keluaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa tabel keluaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan bentuk normal. Ruang subbab sebelumnya ("Latihan menyusun bentuk normal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun bentuk normal" sebagai bekal masuk; tanpa bekal itu, memeriksa tabel keluaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan bentuk normal untuk dipakai pada bab berikutnya, "Soal cerita lampu otomatis". Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem kevalidan berbeda dari kebenaran (sound vs valid) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Soal cerita lampu otomatis</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui membaca aturan nyala; Menyusun tabel; Menuliskan fungsi; Menilai hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan soal cerita lampu otomatis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca aturan nyala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca aturan nyala secara tepat dalam rangkaian soal cerita lampu otomatis. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok membaca aturan nyala tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca aturan nyala dalam soal cerita lampu otomatis</li>
    <li>Kerangka: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat; dimensi hitung terkait: kontraposisi setara implikasi, konvers terbalik arah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: membaca aturan nyala dipahami mengikuti pakem cabang Logika Matematika — kevalidan berbeda dari kebenaran (sound vs valid). Istilah penyusunnya — membaca aturan nyala — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita lampu otomatis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada membaca aturan nyala bertumpu pada pakem cabang ini: proposisi tertutup lawan kalimat terbuka berpredikat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal membaca aturan nyala dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi soal cerita lampu otomatis diambil kasus yang memuat membaca aturan nyala, lalu membaca aturan nyala dikerjakan mengikuti pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data membaca aturan nyala dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga membaca aturan nyala harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita lampu otomatis. Ruang subbab berikutnya ("Menyusun tabel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca aturan nyala meletakkan bekal bagi seluruh rangkaian soal cerita lampu otomatis. Ke depan, hasilnya diteruskan ke "Menyusun tabel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan soal cerita lampu otomatis dengan pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun tabel secara tepat dalam rangkaian soal cerita lampu otomatis. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyusun tabel tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun tabel dalam soal cerita lampu otomatis</li>
    <li>Kerangka: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal; kerangka kerja terkait: kontraposisi setara implikasi, konvers terbalik arah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyusun tabel, dibaca persis dalam pakem cabang Logika Matematika: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Istilah penyusunnya — menyusun tabel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita lampu otomatis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyusun tabel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyusun tabel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita lampu otomatis yang memuat menyusun tabel: diketahui dan ditanyakan ditulis lebih dulu, pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi diterapkan pada menyusun tabel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyusun tabel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyusun tabel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita lampu otomatis. Ruang subbab sebelumnya ("Membaca aturan nyala") dan subbab berikutnya ("Menuliskan fungsi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca aturan nyala" sebagai bekal masuk; tanpa bekal itu, menyusun tabel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menuliskan fungsi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyusun tabel ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Menuliskan fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menuliskan fungsi secara tepat dalam rangkaian soal cerita lampu otomatis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menuliskan fungsi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menuliskan fungsi dalam soal cerita lampu otomatis</li>
    <li>Kerangka: induksi matematis: basis lalu langkah, dan rekursi Fibonacci; dimensi hitung terkait: kontraposisi setara implikasi, konvers terbalik arah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menuliskan fungsi sebagaimana dirumuskan pakem cabang Logika Matematika: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Unsur istilah yang menyusunnya (menuliskan fungsi) diurai lebih dulu, sebab kekeliruan pada soal cerita lampu otomatis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menuliskan fungsi diringkas oleh pakem cabang berikut: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menuliskan fungsi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menuliskan fungsi dari awal sampai akhir: rumusan soal, penerapan pakem kevalidan berbeda dari kebenaran (sound vs valid) pada menuliskan fungsi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menuliskan fungsi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menuliskan fungsi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita lampu otomatis. Ruang subbab sebelumnya ("Menyusun tabel") dan subbab berikutnya ("Menilai hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun tabel" sebagai bekal masuk; tanpa bekal itu, menuliskan fungsi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menilai hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menuliskan fungsi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menuliskan fungsi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam soal cerita lampu otomatis. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Menilai hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menilai hasil secara tepat dalam rangkaian soal cerita lampu otomatis. Pada akhir subbab, pembaca sanggup membedakan menilai hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita lampu otomatis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menilai hasil dalam soal cerita lampu otomatis</li>
    <li>Kerangka: kevalidan berbeda dari kebenaran (sound vs valid); kerangka kerja terkait: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menilai hasil sebagaimana dirumuskan pakem cabang Logika Matematika: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Pembaca dikenalkan pada kosakata pokoknya — menilai hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita lampu otomatis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menilai hasil diringkas oleh pakem cabang berikut: kevalidan berbeda dari kebenaran (sound vs valid). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menilai hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menilai hasil dari awal sampai akhir: rumusan soal, penerapan pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat pada menilai hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menilai hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menilai hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini soal cerita lampu otomatis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menuliskan fungsi") dan subbab berikutnya ("Memeriksa tabel keluaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menuliskan fungsi" sebagai bekal masuk; tanpa bekal itu, menilai hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa tabel keluaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menilai hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa tabel keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa tabel keluaran secara tepat dalam rangkaian soal cerita lampu otomatis. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa tabel keluaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa tabel keluaran dalam soal cerita lampu otomatis</li>
    <li>Kerangka: proposisi tertutup lawan kalimat terbuka berpredikat; dimensi hitung terkait: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa tabel keluaran sebagaimana dirumuskan pakem cabang Logika Matematika: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Istilah penyusunnya — memeriksa tabel keluaran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita lampu otomatis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa tabel keluaran diringkas oleh pakem cabang berikut: kevalidan berbeda dari kebenaran (sound vs valid). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa tabel keluaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa tabel keluaran dari awal sampai akhir: rumusan soal, penerapan pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat pada memeriksa tabel keluaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa tabel keluaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa tabel keluaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini soal cerita lampu otomatis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menilai hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menilai hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa tabel keluaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal soal cerita lampu otomatis untuk dipakai pada bab berikutnya, "Kajian kasus kunci kombinasi". Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa tabel keluaran sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus kunci kombinasi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Bentuk Normal dan Fungsi Boolean" (Bidang Matematika, cabang Logika Matematika, kelompok 01. Logika Proposisional). Isi bab bergerak melalui membaca aturan buka; Menyusun fungsi Boolean; Menyederhanakan; Menilai hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kajian kasus kunci kombinasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca aturan buka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca aturan buka secara tepat dalam rangkaian kajian kasus kunci kombinasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai membaca aturan buka — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca aturan buka dalam kajian kasus kunci kombinasi</li>
    <li>Kerangka: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi; dimensi hitung terkait: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: membaca aturan buka dipahami mengikuti pakem cabang Logika Matematika — tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Unsur istilah yang menyusunnya (membaca aturan buka) diurai lebih dulu, sebab kekeliruan pada kajian kasus kunci kombinasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada membaca aturan buka bertumpu pada pakem cabang ini: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal membaca aturan buka dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus kunci kombinasi diambil kasus yang memuat membaca aturan buka, lalu membaca aturan buka dikerjakan mengikuti pakem induksi matematis: basis lalu langkah, dan rekursi Fibonacci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data membaca aturan buka dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga membaca aturan buka harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus kunci kombinasi. Ruang subbab berikutnya ("Menyusun fungsi Boolean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca aturan buka meletakkan bekal bagi seluruh rangkaian kajian kasus kunci kombinasi. Ke depan, hasilnya diteruskan ke "Menyusun fungsi Boolean", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan kajian kasus kunci kombinasi dengan pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada membaca aturan buka, kekeliruan khas pembaca adalah tertukar antara membaca aturan buka dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun fungsi Boolean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun fungsi Boolean secara tepat dalam rangkaian kajian kasus kunci kombinasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyusun fungsi Boolean — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun fungsi Boolean dalam kajian kasus kunci kombinasi</li>
    <li>Kerangka: kontraposisi setara implikasi, konvers terbalik arah; kerangka kerja terkait: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyusun fungsi Boolean dipahami mengikuti pakem cabang Logika Matematika — tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Unsur istilah yang menyusunnya (menyusun fungsi Boolean) diurai lebih dulu, sebab kekeliruan pada kajian kasus kunci kombinasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyusun fungsi Boolean bertumpu pada pakem cabang ini: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyusun fungsi Boolean dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus kunci kombinasi diambil kasus yang memuat menyusun fungsi Boolean, lalu menyusun fungsi Boolean dikerjakan mengikuti pakem kuantor universal terhadap implikasi, eksistensial terhadap konjungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyusun fungsi Boolean dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyusun fungsi Boolean harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus kunci kombinasi. Ruang subbab sebelumnya ("Membaca aturan buka") dan subbab berikutnya ("Menyederhanakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca aturan buka" sebagai bekal masuk; tanpa bekal itu, menyusun fungsi Boolean kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyederhanakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan kajian kasus kunci kombinasi dengan pakem kontraposisi setara implikasi, konvers terbalik arah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyusun fungsi Boolean, kekeliruan khas pembaca adalah tertukar antara menyusun fungsi Boolean dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menyederhanakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyederhanakan secara tepat dalam rangkaian kajian kasus kunci kombinasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyederhanakan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyederhanakan dalam kajian kasus kunci kombinasi</li>
    <li>Kerangka: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran; dimensi hitung terkait: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyederhanakan, dibaca persis dalam pakem cabang Logika Matematika: tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran. Pembaca dikenalkan pada kosakata pokoknya — menyederhanakan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus kunci kombinasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: induksi matematis: basis lalu langkah, dan rekursi Fibonacci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyederhanakan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyederhanakan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus kunci kombinasi yang memuat menyederhanakan: diketahui dan ditanyakan ditulis lebih dulu, pakem kevalidan berbeda dari kebenaran (sound vs valid) diterapkan pada menyederhanakan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyederhanakan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyederhanakan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus kunci kombinasi. Ruang subbab sebelumnya ("Menyusun fungsi Boolean") dan subbab berikutnya ("Menilai hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun fungsi Boolean" sebagai bekal masuk; tanpa bekal itu, menyederhanakan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menilai hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Logika Matematika, pokok ini bertumpu pada pakem konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyederhanakan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (induksi matematis: basis lalu langkah, dan rekursi Fibonacci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Menilai hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menilai hasil secara tepat dalam rangkaian kajian kasus kunci kombinasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menilai hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menilai hasil dalam kajian kasus kunci kombinasi</li>
    <li>Kerangka: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm; kerangka kerja terkait: hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menilai hasil dipahami mengikuti pakem cabang Logika Matematika — kevalidan berbeda dari kebenaran (sound vs valid). Pembaca dikenalkan pada kosakata pokoknya — menilai hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus kunci kombinasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menilai hasil bertumpu pada pakem cabang ini: modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menilai hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus kunci kombinasi diambil kasus yang memuat menilai hasil, lalu menilai hasil dikerjakan mengikuti pakem bukti kontradiksi (akar 2) dan contoh penyangkal bagi universal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menilai hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menilai hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus kunci kombinasi. Ruang subbab sebelumnya ("Menyederhanakan") dan subbab berikutnya ("Menuliskan fungsi akhir") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyederhanakan" sebagai bekal masuk; tanpa bekal itu, menilai hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menuliskan fungsi akhir", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Logika Matematika, subbab ini menempati simpul yang menghubungkan kajian kasus kunci kombinasi dengan pakem tautologi, kontradiksi, dan kontingensi dalam tabel kebenaran; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menilai hasil, kekeliruan khas pembaca adalah tertukar antara menilai hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Menuliskan fungsi akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menuliskan fungsi akhir secara tepat dalam rangkaian kajian kasus kunci kombinasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menuliskan fungsi akhir tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menuliskan fungsi akhir dalam kajian kasus kunci kombinasi</li>
    <li>Kerangka: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi; dimensi hitung terkait: kuantor universal terhadap implikasi, eksistensial terhadap konjungsi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menuliskan fungsi akhir sebagaimana dirumuskan pakem cabang Logika Matematika: konektor negasi, konjungsi, disjungsi, implikasi, biimplikasi. Pembaca dikenalkan pada kosakata pokoknya — menuliskan fungsi akhir — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus kunci kombinasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menuliskan fungsi akhir diringkas oleh pakem cabang berikut: proposisi tertutup lawan kalimat terbuka berpredikat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menuliskan fungsi akhir pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menuliskan fungsi akhir dari awal sampai akhir: rumusan soal, penerapan pakem hukum De Morgan dan bentuk normal CNF/DNF minterm-maxterm pada menuliskan fungsi akhir, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menuliskan fungsi akhir yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menuliskan fungsi akhir dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus kunci kombinasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menilai hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menilai hasil" sebagai bekal masuk; tanpa bekal itu, menuliskan fungsi akhir kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok 01. Logika Proposisional. Kedudukan subbab ini pada cabang Logika Matematika ditopang oleh pakem modus ponens dan tollens, UI/UG/EI/EG pada bukti predikat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menuliskan fungsi akhir sebagai bahan mentahnya.</p>

  </details>

</details>
