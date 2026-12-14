<h1>Jalur dan Siklus Hamilton</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> jalur dan siklus Hamilton beserta sifat keberadaannya; jalur serta sirkuit Euler menjadi milik Buku 20, pohon menjadi milik Buku 24–25, penelusuran jalur umum menjadi milik Buku 28.</p>

<details>
<summary><h2>Bab 1: Gagasan jalur Hamilton</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui semua simpul dikunjungi sekali; Contoh kecil; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gagasan jalur Hamilton sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Semua simpul dikunjungi sekali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan semua simpul dikunjungi sekali secara tepat dalam rangkaian gagasan jalur Hamilton. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai semua simpul dikunjungi sekali — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok semua simpul dikunjungi sekali dalam gagasan jalur Hamilton</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; dimensi hitung terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: semua simpul dikunjungi sekali dipahami mengikuti pakem cabang Matematika Diskrit — Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Unsur istilah yang menyusunnya (semua simpul dikunjungi sekali) diurai lebih dulu, sebab kekeliruan pada gagasan jalur Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada semua simpul dikunjungi sekali bertumpu pada pakem cabang ini: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal semua simpul dikunjungi sekali dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan jalur Hamilton diambil kasus yang memuat semua simpul dikunjungi sekali, lalu semua simpul dikunjungi sekali dikerjakan mengikuti pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data semua simpul dikunjungi sekali dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga semua simpul dikunjungi sekali harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan jalur Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh kecil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, semua simpul dikunjungi sekali meletakkan bekal bagi seluruh rangkaian gagasan jalur Hamilton. Ke depan, hasilnya diteruskan ke "Contoh kecil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan gagasan jalur Hamilton dengan pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kecil secara tepat dalam rangkaian gagasan jalur Hamilton. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kecil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kecil dalam gagasan jalur Hamilton</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; kerangka kerja terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kecil sebagaimana dirumuskan pakem cabang Matematika Diskrit: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Istilah penyusunnya — contoh kecil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan jalur Hamilton. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kecil diringkas oleh pakem cabang berikut: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kecil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kecil dari awal sampai akhir: rumusan soal, penerapan pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi pada contoh kecil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kecil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kecil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan jalur Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Semua simpul dikunjungi sekali") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Semua simpul dikunjungi sekali" sebagai bekal masuk; tanpa bekal itu, contoh kecil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kecil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian gagasan jalur Hamilton. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan jalur Hamilton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam gagasan jalur Hamilton</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; dimensi hitung terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Matematika Diskrit — stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan jalur Hamilton. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan jalur Hamilton diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan jalur Hamilton. Ruang subbab sebelumnya ("Contoh kecil") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kecil" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan gagasan jalur Hamilton dengan pakem kaidah pencacahan penjumlahan dan perkalian bertingkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian gagasan jalur Hamilton. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam gagasan jalur Hamilton</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; kerangka kerja terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan jalur Hamilton. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: relasi rekurens karakteristik: akar kembar memberi suku n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan jalur Hamilton yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan jalur Hamilton. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menelusuri simpul") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menelusuri simpul", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menelusuri simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menelusuri simpul secara tepat dalam rangkaian gagasan jalur Hamilton. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menelusuri simpul tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menelusuri simpul dalam gagasan jalur Hamilton</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; dimensi hitung terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menelusuri simpul dipahami mengikuti pakem cabang Matematika Diskrit — Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100. Pembaca dikenalkan pada kosakata pokoknya — latihan menelusuri simpul — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gagasan jalur Hamilton, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menelusuri simpul bertumpu pada pakem cabang ini: kaidah pencacahan penjumlahan dan perkalian bertingkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menelusuri simpul dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan jalur Hamilton diambil kasus yang memuat latihan menelusuri simpul, lalu latihan menelusuri simpul dikerjakan mengikuti pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menelusuri simpul dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menelusuri simpul harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan jalur Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, latihan menelusuri simpul kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kunjungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan gagasan jalur Hamilton dengan pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kunjungan secara tepat dalam rangkaian gagasan jalur Hamilton. Pada akhir subbab, pembaca sanggup membedakan memeriksa kunjungan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan jalur Hamilton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kunjungan dalam gagasan jalur Hamilton</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; kerangka kerja terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kunjungan, dibaca persis dalam pakem cabang Matematika Diskrit: kaidah pencacahan penjumlahan dan perkalian bertingkat. Istilah penyusunnya — memeriksa kunjungan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan jalur Hamilton. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kunjungan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kunjungan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan jalur Hamilton yang memuat memeriksa kunjungan: diketahui dan ditanyakan ditulis lebih dulu, pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan diterapkan pada memeriksa kunjungan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kunjungan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kunjungan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan jalur Hamilton. Ruang subbab sebelumnya ("Latihan menelusuri simpul") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menelusuri simpul" sebagai bekal masuk; tanpa bekal itu, memeriksa kunjungan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gagasan jalur Hamilton untuk dipakai pada bab berikutnya, "Siklus Hamilton". Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem relasi rekurens karakteristik: akar kembar memberi suku n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Siklus Hamilton</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui kembali ke simpul awal; Contoh graf; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan siklus Hamilton sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kembali ke simpul awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kembali ke simpul awal secara tepat dalam rangkaian siklus Hamilton. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kembali ke simpul awal — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kembali ke simpul awal dalam siklus Hamilton</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; dimensi hitung terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kembali ke simpul awal sebagaimana dirumuskan pakem cabang Matematika Diskrit: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Unsur istilah yang menyusunnya (kembali ke simpul awal) diurai lebih dulu, sebab kekeliruan pada siklus Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kembali ke simpul awal diringkas oleh pakem cabang berikut: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kembali ke simpul awal pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kembali ke simpul awal dari awal sampai akhir: rumusan soal, penerapan pakem Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil pada kembali ke simpul awal, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kembali ke simpul awal yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kembali ke simpul awal dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini siklus Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh graf") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kembali ke simpul awal meletakkan bekal bagi seluruh rangkaian siklus Hamilton. Ke depan, hasilnya diteruskan ke "Contoh graf", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kembali ke simpul awal sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kembali ke simpul awal rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam siklus Hamilton. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Contoh graf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh graf secara tepat dalam rangkaian siklus Hamilton. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh graf tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh graf dalam siklus Hamilton</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; kerangka kerja terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh graf sebagaimana dirumuskan pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Unsur istilah yang menyusunnya (contoh graf) diurai lebih dulu, sebab kekeliruan pada siklus Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh graf diringkas oleh pakem cabang berikut: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh graf pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh graf dari awal sampai akhir: rumusan soal, penerapan pakem kaidah pencacahan penjumlahan dan perkalian bertingkat pada contoh graf, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh graf yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh graf dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam siklus Hamilton. Ruang subbab sebelumnya ("Kembali ke simpul awal") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kembali ke simpul awal" sebagai bekal masuk; tanpa bekal itu, contoh graf kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh graf sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh graf rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam siklus Hamilton. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian siklus Hamilton. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam siklus Hamilton</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; dimensi hitung terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Matematika Diskrit: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada siklus Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kaidah pencacahan penjumlahan dan perkalian bertingkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang siklus Hamilton yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100 diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini siklus Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh graf") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh graf" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian siklus Hamilton. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam siklus Hamilton</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; kerangka kerja terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Matematika Diskrit: permutasi siklis (n-1)! dan unsur sama terbagi faktorial. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada siklus Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang siklus Hamilton yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam siklus Hamilton. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Memeriksa kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kunjungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kunjungan secara tepat dalam rangkaian siklus Hamilton. Pada akhir subbab, pembaca sanggup membedakan memeriksa kunjungan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam siklus Hamilton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kunjungan dalam siklus Hamilton</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; dimensi hitung terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kunjungan, dibaca persis dalam pakem cabang Matematika Diskrit: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Istilah penyusunnya — memeriksa kunjungan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam siklus Hamilton. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: relasi rekurens karakteristik: akar kembar memberi suku n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kunjungan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kunjungan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang siklus Hamilton yang memuat memeriksa kunjungan: diketahui dan ditanyakan ditulis lebih dulu, pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak diterapkan pada memeriksa kunjungan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kunjungan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kunjungan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam siklus Hamilton. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, memeriksa kunjungan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal siklus Hamilton untuk dipakai pada bab berikutnya, "Perbedaan dengan Euler". Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Perbedaan dengan Euler</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui simpul versus sisi; Contoh pembanding; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbedaan dengan Euler sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Simpul versus sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpul versus sisi secara tepat dalam rangkaian perbedaan dengan Euler. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simpul versus sisi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok simpul versus sisi dalam perbedaan dengan Euler</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; dimensi hitung terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpul versus sisi, dibaca persis dalam pakem cabang Matematika Diskrit: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Pembaca dikenalkan pada kosakata pokoknya — simpul versus sisi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbedaan dengan Euler, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpul versus sisi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpul versus sisi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbedaan dengan Euler yang memuat simpul versus sisi: diketahui dan ditanyakan ditulis lebih dulu, pakem kaidah pencacahan penjumlahan dan perkalian bertingkat diterapkan pada simpul versus sisi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpul versus sisi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpul versus sisi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbedaan dengan Euler. Ruang subbab berikutnya ("Contoh pembanding") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, simpul versus sisi meletakkan bekal bagi seluruh rangkaian perbedaan dengan Euler. Ke depan, hasilnya diteruskan ke "Contoh pembanding", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pembanding secara tepat dalam rangkaian perbedaan dengan Euler. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh pembanding dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pembanding dalam perbedaan dengan Euler</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; kerangka kerja terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh pembanding, dibaca persis dalam pakem cabang Matematika Diskrit: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Istilah penyusunnya — contoh pembanding — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbedaan dengan Euler. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh pembanding.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh pembanding, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbedaan dengan Euler yang memuat contoh pembanding: diketahui dan ditanyakan ditulis lebih dulu, pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan diterapkan pada contoh pembanding baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh pembanding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh pembanding, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbedaan dengan Euler. Ruang subbab sebelumnya ("Simpul versus sisi") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Simpul versus sisi" sebagai bekal masuk; tanpa bekal itu, contoh pembanding kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem relasi rekurens karakteristik: akar kembar memberi suku n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian perbedaan dengan Euler. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam perbedaan dengan Euler</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; dimensi hitung terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Matematika Diskrit: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbedaan dengan Euler, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbedaan dengan Euler yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbedaan dengan Euler. Ruang subbab sebelumnya ("Contoh pembanding") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pembanding" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem kaidah pencacahan penjumlahan dan perkalian bertingkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (formula Euler V-E+F = 2, kromatik, pohon n-1 sisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian perbedaan dengan Euler. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam perbedaan dengan Euler</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; kerangka kerja terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Matematika Diskrit: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbedaan dengan Euler, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbedaan dengan Euler yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100 diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbedaan dengan Euler. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat siklus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat siklus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (formula Euler V-E+F = 2, kromatik, pohon n-1 sisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat siklus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat siklus secara tepat dalam rangkaian perbedaan dengan Euler. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat siklus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat siklus dalam perbedaan dengan Euler</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; dimensi hitung terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat siklus, dibaca persis dalam pakem cabang Matematika Diskrit: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Unsur istilah yang menyusunnya (mencatat siklus) diurai lebih dulu, sebab kekeliruan pada perbedaan dengan Euler umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat siklus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat siklus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbedaan dengan Euler yang memuat mencatat siklus: diketahui dan ditanyakan ditulis lebih dulu, pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan diterapkan pada mencatat siklus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat siklus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat siklus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbedaan dengan Euler dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat siklus kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbedaan dengan Euler untuk dipakai pada bab berikutnya, "Syarat cukup sederhana". Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mencatat siklus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (formula Euler V-E+F = 2, kromatik, pohon n-1 sisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Syarat cukup sederhana</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui derajat minimum cukup besar; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan syarat cukup sederhana sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Derajat minimum cukup besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derajat minimum cukup besar secara tepat dalam rangkaian syarat cukup sederhana. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok derajat minimum cukup besar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok derajat minimum cukup besar dalam syarat cukup sederhana</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; dimensi hitung terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah derajat minimum cukup besar, dibaca persis dalam pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Pembaca dikenalkan pada kosakata pokoknya — derajat minimum cukup besar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di syarat cukup sederhana, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks derajat minimum cukup besar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada derajat minimum cukup besar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang syarat cukup sederhana yang memuat derajat minimum cukup besar: diketahui dan ditanyakan ditulis lebih dulu, pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial diterapkan pada derajat minimum cukup besar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada derajat minimum cukup besar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada derajat minimum cukup besar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam syarat cukup sederhana. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, derajat minimum cukup besar meletakkan bekal bagi seluruh rangkaian syarat cukup sederhana. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem relasi rekurens karakteristik: akar kembar memberi suku n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada derajat minimum cukup besar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian syarat cukup sederhana. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kasus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam syarat cukup sederhana</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; kerangka kerja terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Matematika Diskrit: permutasi siklis (n-1)! dan unsur sama terbagi faktorial. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada syarat cukup sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang syarat cukup sederhana yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam syarat cukup sederhana. Ruang subbab sebelumnya ("Derajat minimum cukup besar") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Derajat minimum cukup besar" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem relasi rekurens karakteristik: akar kembar memberi suku n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian syarat cukup sederhana. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam syarat cukup sederhana</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; dimensi hitung terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Matematika Diskrit: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada syarat cukup sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam syarat cukup sederhana. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian syarat cukup sederhana. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam syarat cukup sederhana</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; kerangka kerja terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Matematika Diskrit — jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam syarat cukup sederhana. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: relasi rekurens karakteristik: akar kembar memberi suku n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi syarat cukup sederhana diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem kaidah pencacahan penjumlahan dan perkalian bertingkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini syarat cukup sederhana dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menelusuri simpul") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menelusuri simpul", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan syarat cukup sederhana dengan pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menelusuri simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menelusuri simpul secara tepat dalam rangkaian syarat cukup sederhana. Pada akhir subbab, pembaca sanggup membedakan latihan menelusuri simpul dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam syarat cukup sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menelusuri simpul dalam syarat cukup sederhana</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dimensi hitung terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menelusuri simpul dipahami mengikuti pakem cabang Matematika Diskrit — Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Unsur istilah yang menyusunnya (latihan menelusuri simpul) diurai lebih dulu, sebab kekeliruan pada syarat cukup sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menelusuri simpul bertumpu pada pakem cabang ini: permutasi siklis (n-1)! dan unsur sama terbagi faktorial. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menelusuri simpul dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi syarat cukup sederhana diambil kasus yang memuat latihan menelusuri simpul, lalu latihan menelusuri simpul dikerjakan mengikuti pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menelusuri simpul dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menelusuri simpul harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam syarat cukup sederhana. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, latihan menelusuri simpul kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kunjungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan syarat cukup sederhana dengan pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kunjungan secara tepat dalam rangkaian syarat cukup sederhana. Pada akhir subbab, pembaca sanggup membedakan memeriksa kunjungan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam syarat cukup sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kunjungan dalam syarat cukup sederhana</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; kerangka kerja terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kunjungan, dibaca persis dalam pakem cabang Matematika Diskrit: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Istilah penyusunnya — memeriksa kunjungan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam syarat cukup sederhana. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: inklusi-eksklusi mengoreksi hitungan ganda himpunan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kunjungan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kunjungan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang syarat cukup sederhana yang memuat memeriksa kunjungan: diketahui dan ditanyakan ditulis lebih dulu, pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan diterapkan pada memeriksa kunjungan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kunjungan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kunjungan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam syarat cukup sederhana. Ruang subbab sebelumnya ("Latihan menelusuri simpul") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menelusuri simpul" sebagai bekal masuk; tanpa bekal itu, memeriksa kunjungan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal syarat cukup sederhana untuk dipakai pada bab berikutnya, "Graf tanpa siklus Hamilton". Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem kaidah pencacahan penjumlahan dan perkalian bertingkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Graf tanpa siklus Hamilton</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui contoh penyangkal; Memeriksa hasil; Menyimpulkan; Menuliskan rapi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan graf tanpa siklus Hamilton sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh penyangkal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh penyangkal secara tepat dalam rangkaian graf tanpa siklus Hamilton. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh penyangkal — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh penyangkal dalam graf tanpa siklus Hamilton</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; dimensi hitung terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh penyangkal dipahami mengikuti pakem cabang Matematika Diskrit — jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Unsur istilah yang menyusunnya (contoh penyangkal) diurai lebih dulu, sebab kekeliruan pada graf tanpa siklus Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh penyangkal bertumpu pada pakem cabang ini: relasi rekurens karakteristik: akar kembar memberi suku n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh penyangkal dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi graf tanpa siklus Hamilton diambil kasus yang memuat contoh penyangkal, lalu contoh penyangkal dikerjakan mengikuti pakem Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh penyangkal dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh penyangkal harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam graf tanpa siklus Hamilton. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh penyangkal meletakkan bekal bagi seluruh rangkaian graf tanpa siklus Hamilton. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan graf tanpa siklus Hamilton dengan pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian graf tanpa siklus Hamilton. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam graf tanpa siklus Hamilton</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; kerangka kerja terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam graf tanpa siklus Hamilton. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang graf tanpa siklus Hamilton yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam graf tanpa siklus Hamilton. Ruang subbab sebelumnya ("Contoh penyangkal") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh penyangkal" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem relasi rekurens karakteristik: akar kembar memberi suku n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian graf tanpa siklus Hamilton. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam graf tanpa siklus Hamilton</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; dimensi hitung terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam graf tanpa siklus Hamilton. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang graf tanpa siklus Hamilton yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem kaidah pencacahan penjumlahan dan perkalian bertingkat diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini graf tanpa siklus Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Menuliskan rapi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menuliskan rapi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Menuliskan rapi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menuliskan rapi secara tepat dalam rangkaian graf tanpa siklus Hamilton. Pada akhir subbab, pembaca sanggup membedakan menuliskan rapi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam graf tanpa siklus Hamilton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menuliskan rapi dalam graf tanpa siklus Hamilton</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; kerangka kerja terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menuliskan rapi dipahami mengikuti pakem cabang Matematika Diskrit — jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Unsur istilah yang menyusunnya (menuliskan rapi) diurai lebih dulu, sebab kekeliruan pada graf tanpa siklus Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menuliskan rapi bertumpu pada pakem cabang ini: permutasi siklis (n-1)! dan unsur sama terbagi faktorial. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menuliskan rapi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi graf tanpa siklus Hamilton diambil kasus yang memuat menuliskan rapi, lalu menuliskan rapi dikerjakan mengikuti pakem Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menuliskan rapi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menuliskan rapi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam graf tanpa siklus Hamilton. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, menuliskan rapi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kunjungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan graf tanpa siklus Hamilton dengan pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kunjungan secara tepat dalam rangkaian graf tanpa siklus Hamilton. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kunjungan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kunjungan dalam graf tanpa siklus Hamilton</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; dimensi hitung terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kunjungan dipahami mengikuti pakem cabang Matematika Diskrit — jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kunjungan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di graf tanpa siklus Hamilton, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kunjungan bertumpu pada pakem cabang ini: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kunjungan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi graf tanpa siklus Hamilton diambil kasus yang memuat memeriksa kunjungan, lalu memeriksa kunjungan dikerjakan mengikuti pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kunjungan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kunjungan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam graf tanpa siklus Hamilton. Ruang subbab sebelumnya ("Menuliskan rapi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menuliskan rapi" sebagai bekal masuk; tanpa bekal itu, memeriksa kunjungan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal graf tanpa siklus Hamilton untuk dipakai pada bab berikutnya, "Mencari siklus dengan mencoba". Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan graf tanpa siklus Hamilton dengan pakem Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Mencari siklus dengan mencoba</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui menelusuri simpul; Menandai kunjungan; Contoh kecil; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mencari siklus dengan mencoba sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Menelusuri simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menelusuri simpul secara tepat dalam rangkaian mencari siklus dengan mencoba. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menelusuri simpul tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menelusuri simpul dalam mencari siklus dengan mencoba</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; dimensi hitung terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menelusuri simpul, dibaca persis dalam pakem cabang Matematika Diskrit: inklusi-eksklusi mengoreksi hitungan ganda himpunan. Istilah penyusunnya — menelusuri simpul — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mencari siklus dengan mencoba. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: relasi rekurens karakteristik: akar kembar memberi suku n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menelusuri simpul.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menelusuri simpul, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mencari siklus dengan mencoba yang memuat menelusuri simpul: diketahui dan ditanyakan ditulis lebih dulu, pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit diterapkan pada menelusuri simpul baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menelusuri simpul diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menelusuri simpul, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mencari siklus dengan mencoba. Ruang subbab berikutnya ("Menandai kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, menelusuri simpul meletakkan bekal bagi seluruh rangkaian mencari siklus dengan mencoba. Ke depan, hasilnya diteruskan ke "Menandai kunjungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Menandai kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menandai kunjungan secara tepat dalam rangkaian mencari siklus dengan mencoba. Pada akhir subbab, pembaca sanggup membedakan menandai kunjungan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mencari siklus dengan mencoba.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menandai kunjungan dalam mencari siklus dengan mencoba</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; kerangka kerja terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menandai kunjungan dipahami mengikuti pakem cabang Matematika Diskrit — permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak. Pembaca dikenalkan pada kosakata pokoknya — menandai kunjungan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mencari siklus dengan mencoba, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menandai kunjungan bertumpu pada pakem cabang ini: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menandai kunjungan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mencari siklus dengan mencoba diambil kasus yang memuat menandai kunjungan, lalu menandai kunjungan dikerjakan mengikuti pakem relasi rekurens karakteristik: akar kembar memberi suku n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menandai kunjungan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menandai kunjungan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mencari siklus dengan mencoba dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menelusuri simpul") dan subbab berikutnya ("Contoh kecil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menelusuri simpul" sebagai bekal masuk; tanpa bekal itu, menandai kunjungan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh kecil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan mencari siklus dengan mencoba dengan pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Contoh kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kecil secara tepat dalam rangkaian mencari siklus dengan mencoba. Pada akhir subbab, pembaca sanggup membedakan contoh kecil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mencari siklus dengan mencoba.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kecil dalam mencari siklus dengan mencoba</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; dimensi hitung terkait: permutasi siklis (n-1)! dan unsur sama terbagi faktorial</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kecil dipahami mengikuti pakem cabang Matematika Diskrit — relasi rekurens karakteristik: akar kembar memberi suku n. Istilah penyusunnya — contoh kecil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mencari siklus dengan mencoba. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kecil bertumpu pada pakem cabang ini: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kecil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mencari siklus dengan mencoba diambil kasus yang memuat contoh kecil, lalu contoh kecil dikerjakan mengikuti pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kecil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kecil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mencari siklus dengan mencoba. Ruang subbab sebelumnya ("Menandai kunjungan") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menandai kunjungan" sebagai bekal masuk; tanpa bekal itu, contoh kecil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan mencari siklus dengan mencoba dengan pakem kaidah pencacahan penjumlahan dan perkalian bertingkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh kecil, kekeliruan khas pembaca adalah tertukar antara contoh kecil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian mencari siklus dengan mencoba. Pada akhir subbab, pembaca sanggup membedakan memeriksa dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mencari siklus dengan mencoba.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam mencari siklus dengan mencoba</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; kerangka kerja terkait: permutasi siklis (n-1)! dan unsur sama terbagi faktorial</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa dipahami mengikuti pakem cabang Matematika Diskrit — Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100. Unsur istilah yang menyusunnya (memeriksa) diurai lebih dulu, sebab kekeliruan pada mencari siklus dengan mencoba umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa bertumpu pada pakem cabang ini: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mencari siklus dengan mencoba diambil kasus yang memuat memeriksa, lalu memeriksa dikerjakan mengikuti pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mencari siklus dengan mencoba. Ruang subbab sebelumnya ("Contoh kecil") dan subbab berikutnya ("Mencatat siklus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kecil" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat siklus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan mencari siklus dengan mencoba dengan pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat siklus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat siklus secara tepat dalam rangkaian mencari siklus dengan mencoba. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat siklus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat siklus dalam mencari siklus dengan mencoba</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dimensi hitung terkait: permutasi siklis (n-1)! dan unsur sama terbagi faktorial</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat siklus dipahami mengikuti pakem cabang Matematika Diskrit — Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Pembaca dikenalkan pada kosakata pokoknya — mencatat siklus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mencari siklus dengan mencoba, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat siklus bertumpu pada pakem cabang ini: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat siklus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mencari siklus dengan mencoba diambil kasus yang memuat mencatat siklus, lalu mencatat siklus dikerjakan mengikuti pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat siklus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat siklus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mencari siklus dengan mencoba dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, mencatat siklus kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mencari siklus dengan mencoba untuk dipakai pada bab berikutnya, "Hamilton pada graf lengkap". Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan mencari siklus dengan mencoba dengan pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Hamilton pada graf lengkap</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui selalu ada siklus; Contoh kecil; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan hamilton pada graf lengkap sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Selalu ada siklus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan selalu ada siklus secara tepat dalam rangkaian hamilton pada graf lengkap. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil selalu ada siklus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok selalu ada siklus dalam hamilton pada graf lengkap</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; dimensi hitung terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti selalu ada siklus sebagaimana dirumuskan pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Unsur istilah yang menyusunnya (selalu ada siklus) diurai lebih dulu, sebab kekeliruan pada hamilton pada graf lengkap umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur selalu ada siklus diringkas oleh pakem cabang berikut: permutasi siklis (n-1)! dan unsur sama terbagi faktorial. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi selalu ada siklus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus selalu ada siklus dari awal sampai akhir: rumusan soal, penerapan pakem relasi rekurens karakteristik: akar kembar memberi suku n pada selalu ada siklus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data selalu ada siklus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang selalu ada siklus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam hamilton pada graf lengkap. Ruang subbab berikutnya ("Contoh kecil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, selalu ada siklus meletakkan bekal bagi seluruh rangkaian hamilton pada graf lengkap. Ke depan, hasilnya diteruskan ke "Contoh kecil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil selalu ada siklus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kecil secara tepat dalam rangkaian hamilton pada graf lengkap. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kecil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kecil dalam hamilton pada graf lengkap</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; kerangka kerja terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kecil, dibaca persis dalam pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Unsur istilah yang menyusunnya (contoh kecil) diurai lebih dulu, sebab kekeliruan pada hamilton pada graf lengkap umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kecil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kecil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hamilton pada graf lengkap yang memuat contoh kecil: diketahui dan ditanyakan ditulis lebih dulu, pakem relasi rekurens karakteristik: akar kembar memberi suku n diterapkan pada contoh kecil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kecil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kecil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini hamilton pada graf lengkap dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Selalu ada siklus") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Selalu ada siklus" sebagai bekal masuk; tanpa bekal itu, contoh kecil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian hamilton pada graf lengkap. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam hamilton pada graf lengkap</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; dimensi hitung terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada hamilton pada graf lengkap umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: inklusi-eksklusi mengoreksi hitungan ganda himpunan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hamilton pada graf lengkap yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam hamilton pada graf lengkap. Ruang subbab sebelumnya ("Contoh kecil") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kecil" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian hamilton pada graf lengkap. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam hamilton pada graf lengkap</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; kerangka kerja terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Matematika Diskrit — jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hamilton pada graf lengkap, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hamilton pada graf lengkap diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem relasi rekurens karakteristik: akar kembar memberi suku n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam hamilton pada graf lengkap. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menelusuri simpul") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menelusuri simpul", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan hamilton pada graf lengkap dengan pakem kaidah pencacahan penjumlahan dan perkalian bertingkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan, kekeliruan khas pembaca adalah tertukar antara menyimpulkan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menelusuri simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menelusuri simpul secara tepat dalam rangkaian hamilton pada graf lengkap. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menelusuri simpul — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menelusuri simpul dalam hamilton pada graf lengkap</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; dimensi hitung terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menelusuri simpul dipahami mengikuti pakem cabang Matematika Diskrit — jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Istilah penyusunnya — latihan menelusuri simpul — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hamilton pada graf lengkap. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menelusuri simpul bertumpu pada pakem cabang ini: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menelusuri simpul dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hamilton pada graf lengkap diambil kasus yang memuat latihan menelusuri simpul, lalu latihan menelusuri simpul dikerjakan mengikuti pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menelusuri simpul dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menelusuri simpul harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam hamilton pada graf lengkap. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, latihan menelusuri simpul kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kunjungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan hamilton pada graf lengkap dengan pakem kaidah pencacahan penjumlahan dan perkalian bertingkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kunjungan secara tepat dalam rangkaian hamilton pada graf lengkap. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kunjungan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kunjungan dalam hamilton pada graf lengkap</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; kerangka kerja terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kunjungan sebagaimana dirumuskan pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kunjungan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hamilton pada graf lengkap, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kunjungan diringkas oleh pakem cabang berikut: inklusi-eksklusi mengoreksi hitungan ganda himpunan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kunjungan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kunjungan dari awal sampai akhir: rumusan soal, penerapan pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit pada memeriksa kunjungan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kunjungan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kunjungan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hamilton pada graf lengkap. Ruang subbab sebelumnya ("Latihan menelusuri simpul") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menelusuri simpul" sebagai bekal masuk; tanpa bekal itu, memeriksa kunjungan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal hamilton pada graf lengkap untuk dipakai pada bab berikutnya, "Hamilton pada graf dua sisi". Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kunjungan sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Hamilton pada graf dua sisi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui syarat jumlah seimbang; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan hamilton pada graf dua sisi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Syarat jumlah seimbang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan syarat jumlah seimbang secara tepat dalam rangkaian hamilton pada graf dua sisi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok syarat jumlah seimbang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok syarat jumlah seimbang dalam hamilton pada graf dua sisi</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; dimensi hitung terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah syarat jumlah seimbang, dibaca persis dalam pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Istilah penyusunnya — syarat jumlah seimbang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hamilton pada graf dua sisi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks syarat jumlah seimbang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada syarat jumlah seimbang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hamilton pada graf dua sisi yang memuat syarat jumlah seimbang: diketahui dan ditanyakan ditulis lebih dulu, pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan diterapkan pada syarat jumlah seimbang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada syarat jumlah seimbang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada syarat jumlah seimbang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hamilton pada graf dua sisi. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, syarat jumlah seimbang meletakkan bekal bagi seluruh rangkaian hamilton pada graf dua sisi. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada syarat jumlah seimbang ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (formula Euler V-E+F = 2, kromatik, pohon n-1 sisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian hamilton pada graf dua sisi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kasus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam hamilton pada graf dua sisi</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; kerangka kerja terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hamilton pada graf dua sisi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hamilton pada graf dua sisi yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hamilton pada graf dua sisi. Ruang subbab sebelumnya ("Syarat jumlah seimbang") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Syarat jumlah seimbang" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh kasus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (formula Euler V-E+F = 2, kromatik, pohon n-1 sisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian hamilton pada graf dua sisi. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam hamilton pada graf dua sisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam hamilton pada graf dua sisi</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; dimensi hitung terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Matematika Diskrit: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hamilton pada graf dua sisi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hamilton pada graf dua sisi yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem kaidah pencacahan penjumlahan dan perkalian bertingkat diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini hamilton pada graf dua sisi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian hamilton pada graf dua sisi. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam hamilton pada graf dua sisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam hamilton pada graf dua sisi</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; kerangka kerja terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Matematika Diskrit — formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hamilton pada graf dua sisi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hamilton pada graf dua sisi diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam hamilton pada graf dua sisi. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Memeriksa kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kunjungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan hamilton pada graf dua sisi dengan pakem kaidah pencacahan penjumlahan dan perkalian bertingkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan, kekeliruan khas pembaca adalah tertukar antara menyimpulkan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kunjungan secara tepat dalam rangkaian hamilton pada graf dua sisi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kunjungan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kunjungan dalam hamilton pada graf dua sisi</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dimensi hitung terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kunjungan dipahami mengikuti pakem cabang Matematika Diskrit — formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Unsur istilah yang menyusunnya (memeriksa kunjungan) diurai lebih dulu, sebab kekeliruan pada hamilton pada graf dua sisi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kunjungan bertumpu pada pakem cabang ini: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kunjungan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hamilton pada graf dua sisi diambil kasus yang memuat memeriksa kunjungan, lalu memeriksa kunjungan dikerjakan mengikuti pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kunjungan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kunjungan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hamilton pada graf dua sisi. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, memeriksa kunjungan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal hamilton pada graf dua sisi untuk dipakai pada bab berikutnya, "Hamilton pada papan catur". Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan hamilton pada graf dua sisi dengan pakem kaidah pencacahan penjumlahan dan perkalian bertingkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa kunjungan, kekeliruan khas pembaca adalah tertukar antara memeriksa kunjungan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Hamilton pada papan catur</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui langkah kuda berkeliling; Contoh papan kecil; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan hamilton pada papan catur sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Langkah kuda berkeliling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan langkah kuda berkeliling secara tepat dalam rangkaian hamilton pada papan catur. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil langkah kuda berkeliling dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok langkah kuda berkeliling dalam hamilton pada papan catur</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; dimensi hitung terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti langkah kuda berkeliling sebagaimana dirumuskan pakem cabang Matematika Diskrit: relasi rekurens karakteristik: akar kembar memberi suku n. Istilah penyusunnya — langkah kuda berkeliling — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hamilton pada papan catur. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur langkah kuda berkeliling diringkas oleh pakem cabang berikut: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi langkah kuda berkeliling pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus langkah kuda berkeliling dari awal sampai akhir: rumusan soal, penerapan pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan pada langkah kuda berkeliling, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data langkah kuda berkeliling yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang langkah kuda berkeliling dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini hamilton pada papan catur dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh papan kecil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, langkah kuda berkeliling meletakkan bekal bagi seluruh rangkaian hamilton pada papan catur. Ke depan, hasilnya diteruskan ke "Contoh papan kecil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil langkah kuda berkeliling sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada langkah kuda berkeliling rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam hamilton pada papan catur. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Contoh papan kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh papan kecil secara tepat dalam rangkaian hamilton pada papan catur. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh papan kecil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh papan kecil dalam hamilton pada papan catur</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; kerangka kerja terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh papan kecil sebagaimana dirumuskan pakem cabang Matematika Diskrit: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Pembaca dikenalkan pada kosakata pokoknya — contoh papan kecil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hamilton pada papan catur, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh papan kecil diringkas oleh pakem cabang berikut: kaidah pencacahan penjumlahan dan perkalian bertingkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh papan kecil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh papan kecil dari awal sampai akhir: rumusan soal, penerapan pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial pada contoh papan kecil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh papan kecil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh papan kecil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hamilton pada papan catur. Ruang subbab sebelumnya ("Langkah kuda berkeliling") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Langkah kuda berkeliling" sebagai bekal masuk; tanpa bekal itu, contoh papan kecil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh papan kecil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian hamilton pada papan catur. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam hamilton pada papan catur</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; dimensi hitung terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Matematika Diskrit: relasi rekurens karakteristik: akar kembar memberi suku n. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hamilton pada papan catur. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hamilton pada papan catur yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem kaidah pencacahan penjumlahan dan perkalian bertingkat diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hamilton pada papan catur. Ruang subbab sebelumnya ("Contoh papan kecil") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh papan kecil" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (formula Euler V-E+F = 2, kromatik, pohon n-1 sisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian hamilton pada papan catur. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam hamilton pada papan catur</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; kerangka kerja terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Matematika Diskrit: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada hamilton pada papan catur umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: relasi rekurens karakteristik: akar kembar memberi suku n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hamilton pada papan catur. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat siklus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat siklus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat siklus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat siklus secara tepat dalam rangkaian hamilton pada papan catur. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat siklus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat siklus dalam hamilton pada papan catur</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; dimensi hitung terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat siklus, dibaca persis dalam pakem cabang Matematika Diskrit: kaidah pencacahan penjumlahan dan perkalian bertingkat. Pembaca dikenalkan pada kosakata pokoknya — mencatat siklus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hamilton pada papan catur, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat siklus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat siklus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hamilton pada papan catur yang memuat mencatat siklus: diketahui dan ditanyakan ditulis lebih dulu, pakem Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil diterapkan pada mencatat siklus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat siklus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat siklus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hamilton pada papan catur. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat siklus kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal hamilton pada papan catur untuk dipakai pada bab berikutnya, "Siklus Hamilton untuk rute keliling". Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mencatat siklus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (formula Euler V-E+F = 2, kromatik, pohon n-1 sisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Siklus Hamilton untuk rute keliling</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui contoh rute; Memeriksa hasil; Menyimpulkan; Menuliskan rapi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan siklus Hamilton untuk rute keliling sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh rute</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh rute secara tepat dalam rangkaian siklus Hamilton untuk rute keliling. Pada akhir subbab, pembaca sanggup membedakan contoh rute dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam siklus Hamilton untuk rute keliling.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh rute dalam siklus Hamilton untuk rute keliling</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; dimensi hitung terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh rute sebagaimana dirumuskan pakem cabang Matematika Diskrit: permutasi siklis (n-1)! dan unsur sama terbagi faktorial. Istilah penyusunnya — contoh rute — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam siklus Hamilton untuk rute keliling. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh rute diringkas oleh pakem cabang berikut: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh rute pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh rute dari awal sampai akhir: rumusan soal, penerapan pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit pada contoh rute, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh rute yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh rute dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini siklus Hamilton untuk rute keliling dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh rute meletakkan bekal bagi seluruh rangkaian siklus Hamilton untuk rute keliling. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem kaidah pencacahan penjumlahan dan perkalian bertingkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh rute sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh rute rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam siklus Hamilton untuk rute keliling. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian siklus Hamilton untuk rute keliling. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam siklus Hamilton untuk rute keliling</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; kerangka kerja terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Matematika Diskrit: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di siklus Hamilton untuk rute keliling, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem kaidah pencacahan penjumlahan dan perkalian bertingkat pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam siklus Hamilton untuk rute keliling. Ruang subbab sebelumnya ("Contoh rute") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh rute" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem relasi rekurens karakteristik: akar kembar memberi suku n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam siklus Hamilton untuk rute keliling. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian siklus Hamilton untuk rute keliling. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam siklus Hamilton untuk rute keliling</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; dimensi hitung terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Matematika Diskrit: kaidah pencacahan penjumlahan dan perkalian bertingkat. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada siklus Hamilton untuk rute keliling umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam siklus Hamilton untuk rute keliling. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Menuliskan rapi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menuliskan rapi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyimpulkan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam siklus Hamilton untuk rute keliling. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Menuliskan rapi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menuliskan rapi secara tepat dalam rangkaian siklus Hamilton untuk rute keliling. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menuliskan rapi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menuliskan rapi dalam siklus Hamilton untuk rute keliling</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; kerangka kerja terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menuliskan rapi, dibaca persis dalam pakem cabang Matematika Diskrit: kaidah pencacahan penjumlahan dan perkalian bertingkat. Istilah penyusunnya — menuliskan rapi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam siklus Hamilton untuk rute keliling. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menuliskan rapi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menuliskan rapi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang siklus Hamilton untuk rute keliling yang memuat menuliskan rapi: diketahui dan ditanyakan ditulis lebih dulu, pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial diterapkan pada menuliskan rapi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menuliskan rapi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menuliskan rapi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam siklus Hamilton untuk rute keliling. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menelusuri simpul") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, menuliskan rapi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menelusuri simpul", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menelusuri simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menelusuri simpul secara tepat dalam rangkaian siklus Hamilton untuk rute keliling. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menelusuri simpul dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menelusuri simpul dalam siklus Hamilton untuk rute keliling</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; dimensi hitung terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menelusuri simpul sebagaimana dirumuskan pakem cabang Matematika Diskrit: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Istilah penyusunnya — latihan menelusuri simpul — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam siklus Hamilton untuk rute keliling. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menelusuri simpul diringkas oleh pakem cabang berikut: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menelusuri simpul pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menelusuri simpul dari awal sampai akhir: rumusan soal, penerapan pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi pada latihan menelusuri simpul, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menelusuri simpul yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menelusuri simpul dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam siklus Hamilton untuk rute keliling. Ruang subbab sebelumnya ("Menuliskan rapi") dan subbab berikutnya ("Memeriksa kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menuliskan rapi" sebagai bekal masuk; tanpa bekal itu, latihan menelusuri simpul kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kunjungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem kaidah pencacahan penjumlahan dan perkalian bertingkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menelusuri simpul sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kunjungan secara tepat dalam rangkaian siklus Hamilton untuk rute keliling. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kunjungan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kunjungan dalam siklus Hamilton untuk rute keliling</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; kerangka kerja terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kunjungan, dibaca persis dalam pakem cabang Matematika Diskrit: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak. Istilah penyusunnya — memeriksa kunjungan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam siklus Hamilton untuk rute keliling. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kunjungan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kunjungan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang siklus Hamilton untuk rute keliling yang memuat memeriksa kunjungan: diketahui dan ditanyakan ditulis lebih dulu, pakem kaidah pencacahan penjumlahan dan perkalian bertingkat diterapkan pada memeriksa kunjungan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kunjungan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kunjungan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam siklus Hamilton untuk rute keliling. Ruang subbab sebelumnya ("Latihan menelusuri simpul") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menelusuri simpul" sebagai bekal masuk; tanpa bekal itu, memeriksa kunjungan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal siklus Hamilton untuk rute keliling untuk dipakai pada bab berikutnya, "Tabel kasus Hamilton". Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel kasus Hamilton</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui kolom graf; Kolom hasil; Contoh pengisian; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tabel kasus Hamilton sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kolom graf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom graf secara tepat dalam rangkaian tabel kasus Hamilton. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kolom graf dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom graf dalam tabel kasus Hamilton</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; dimensi hitung terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kolom graf sebagaimana dirumuskan pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Unsur istilah yang menyusunnya (kolom graf) diurai lebih dulu, sebab kekeliruan pada tabel kasus Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kolom graf diringkas oleh pakem cabang berikut: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kolom graf pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kolom graf dari awal sampai akhir: rumusan soal, penerapan pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial pada kolom graf, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kolom graf yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kolom graf dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel kasus Hamilton. Ruang subbab berikutnya ("Kolom hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kolom graf meletakkan bekal bagi seluruh rangkaian tabel kasus Hamilton. Ke depan, hasilnya diteruskan ke "Kolom hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kolom graf sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Kolom hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom hasil secara tepat dalam rangkaian tabel kasus Hamilton. Pada akhir subbab, pembaca sanggup membedakan kolom hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel kasus Hamilton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom hasil dalam tabel kasus Hamilton</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; kerangka kerja terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kolom hasil sebagaimana dirumuskan pakem cabang Matematika Diskrit: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Pembaca dikenalkan pada kosakata pokoknya — kolom hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel kasus Hamilton, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kolom hasil diringkas oleh pakem cabang berikut: inklusi-eksklusi mengoreksi hitungan ganda himpunan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kolom hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kolom hasil dari awal sampai akhir: rumusan soal, penerapan pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi pada kolom hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kolom hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kolom hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tabel kasus Hamilton. Ruang subbab sebelumnya ("Kolom graf") dan subbab berikutnya ("Contoh pengisian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom graf" sebagai bekal masuk; tanpa bekal itu, kolom hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh pengisian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kolom hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pengisian secara tepat dalam rangkaian tabel kasus Hamilton. Pada akhir subbab, pembaca sanggup membedakan contoh pengisian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel kasus Hamilton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pengisian dalam tabel kasus Hamilton</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; dimensi hitung terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh pengisian dipahami mengikuti pakem cabang Matematika Diskrit — stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Pembaca dikenalkan pada kosakata pokoknya — contoh pengisian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel kasus Hamilton, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh pengisian bertumpu pada pakem cabang ini: inklusi-eksklusi mengoreksi hitungan ganda himpunan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh pengisian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tabel kasus Hamilton diambil kasus yang memuat contoh pengisian, lalu contoh pengisian dikerjakan mengikuti pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh pengisian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh pengisian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tabel kasus Hamilton. Ruang subbab sebelumnya ("Kolom hasil") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom hasil" sebagai bekal masuk; tanpa bekal itu, contoh pengisian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan tabel kasus Hamilton dengan pakem Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian tabel kasus Hamilton. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam tabel kasus Hamilton</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; kerangka kerja terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Matematika Diskrit: permutasi siklis (n-1)! dan unsur sama terbagi faktorial. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tabel kasus Hamilton. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel kasus Hamilton yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem relasi rekurens karakteristik: akar kembar memberi suku n diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel kasus Hamilton. Ruang subbab sebelumnya ("Contoh pengisian") dan subbab berikutnya ("Memeriksa kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pengisian" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kunjungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kunjungan secara tepat dalam rangkaian tabel kasus Hamilton. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kunjungan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kunjungan dalam tabel kasus Hamilton</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; dimensi hitung terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kunjungan dipahami mengikuti pakem cabang Matematika Diskrit — inklusi-eksklusi mengoreksi hitungan ganda himpunan. Unsur istilah yang menyusunnya (memeriksa kunjungan) diurai lebih dulu, sebab kekeliruan pada tabel kasus Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kunjungan bertumpu pada pakem cabang ini: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kunjungan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tabel kasus Hamilton diambil kasus yang memuat memeriksa kunjungan, lalu memeriksa kunjungan dikerjakan mengikuti pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kunjungan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kunjungan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel kasus Hamilton. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kunjungan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal tabel kasus Hamilton untuk dipakai pada bab berikutnya, "Kesalahan umum Hamilton". Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan tabel kasus Hamilton dengan pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum Hamilton</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui tertukar dengan Euler; Menyimpulkan dari satu percobaan; Lupa simpul berulang; Cara memperbaiki. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kesalahan umum Hamilton sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Tertukar dengan Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tertukar dengan Euler secara tepat dalam rangkaian kesalahan umum Hamilton. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tertukar dengan Euler dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok tertukar dengan Euler dalam kesalahan umum Hamilton</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; dimensi hitung terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tertukar dengan Euler dipahami mengikuti pakem cabang Matematika Diskrit — formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Pembaca dikenalkan pada kosakata pokoknya — tertukar dengan Euler — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum Hamilton, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tertukar dengan Euler bertumpu pada pakem cabang ini: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tertukar dengan Euler dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum Hamilton diambil kasus yang memuat tertukar dengan Euler, lalu tertukar dengan Euler dikerjakan mengikuti pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tertukar dengan Euler dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tertukar dengan Euler harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum Hamilton. Ruang subbab berikutnya ("Menyimpulkan dari satu percobaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tertukar dengan Euler meletakkan bekal bagi seluruh rangkaian kesalahan umum Hamilton. Ke depan, hasilnya diteruskan ke "Menyimpulkan dari satu percobaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan kesalahan umum Hamilton dengan pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Menyimpulkan dari satu percobaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan dari satu percobaan secara tepat dalam rangkaian kesalahan umum Hamilton. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan dari satu percobaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dari satu percobaan dalam kesalahan umum Hamilton</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; kerangka kerja terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dari satu percobaan dipahami mengikuti pakem cabang Matematika Diskrit — Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100. Istilah penyusunnya — menyimpulkan dari satu percobaan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum Hamilton. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan dari satu percobaan bertumpu pada pakem cabang ini: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dari satu percobaan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum Hamilton diambil kasus yang memuat menyimpulkan dari satu percobaan, lalu menyimpulkan dari satu percobaan dikerjakan mengikuti pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari satu percobaan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan dari satu percobaan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum Hamilton. Ruang subbab sebelumnya ("Tertukar dengan Euler") dan subbab berikutnya ("Lupa simpul berulang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Tertukar dengan Euler" sebagai bekal masuk; tanpa bekal itu, menyimpulkan dari satu percobaan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Lupa simpul berulang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan kesalahan umum Hamilton dengan pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Lupa simpul berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lupa simpul berulang secara tepat dalam rangkaian kesalahan umum Hamilton. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai lupa simpul berulang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok lupa simpul berulang dalam kesalahan umum Hamilton</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; dimensi hitung terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lupa simpul berulang, dibaca persis dalam pakem cabang Matematika Diskrit: relasi rekurens karakteristik: akar kembar memberi suku n. Unsur istilah yang menyusunnya (lupa simpul berulang) diurai lebih dulu, sebab kekeliruan pada kesalahan umum Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lupa simpul berulang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lupa simpul berulang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum Hamilton yang memuat lupa simpul berulang: diketahui dan ditanyakan ditulis lebih dulu, pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi diterapkan pada lupa simpul berulang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lupa simpul berulang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lupa simpul berulang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum Hamilton. Ruang subbab sebelumnya ("Menyimpulkan dari satu percobaan") dan subbab berikutnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan dari satu percobaan" sebagai bekal masuk; tanpa bekal itu, lupa simpul berulang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Cara memperbaiki", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara memperbaiki secara tepat dalam rangkaian kesalahan umum Hamilton. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cara memperbaiki dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok cara memperbaiki dalam kesalahan umum Hamilton</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; kerangka kerja terkait: permutasi siklis (n-1)! dan unsur sama terbagi faktorial</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cara memperbaiki dipahami mengikuti pakem cabang Matematika Diskrit — Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Pembaca dikenalkan pada kosakata pokoknya — cara memperbaiki — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum Hamilton, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cara memperbaiki bertumpu pada pakem cabang ini: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cara memperbaiki dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum Hamilton diambil kasus yang memuat cara memperbaiki, lalu cara memperbaiki dikerjakan mengikuti pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cara memperbaiki dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cara memperbaiki harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Lupa simpul berulang") dan subbab berikutnya ("Mencatat siklus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Lupa simpul berulang" sebagai bekal masuk; tanpa bekal itu, cara memperbaiki kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat siklus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan kesalahan umum Hamilton dengan pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat siklus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat siklus secara tepat dalam rangkaian kesalahan umum Hamilton. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat siklus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat siklus dalam kesalahan umum Hamilton</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; dimensi hitung terkait: permutasi siklis (n-1)! dan unsur sama terbagi faktorial</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat siklus, dibaca persis dalam pakem cabang Matematika Diskrit: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100. Unsur istilah yang menyusunnya (mencatat siklus) diurai lebih dulu, sebab kekeliruan pada kesalahan umum Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: permutasi siklis (n-1)! dan unsur sama terbagi faktorial. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat siklus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat siklus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum Hamilton yang memuat mencatat siklus: diketahui dan ditanyakan ditulis lebih dulu, pakem kaidah pencacahan penjumlahan dan perkalian bertingkat diterapkan pada mencatat siklus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat siklus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat siklus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Cara memperbaiki" sebagai bekal masuk; tanpa bekal itu, mencatat siklus kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kesalahan umum Hamilton untuk dipakai pada bab berikutnya, "Latihan memeriksa Hamilton". Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan memeriksa Hamilton</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui soal graf kecil; Soal graf sedang; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan memeriksa Hamilton sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal graf kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal graf kecil secara tepat dalam rangkaian latihan memeriksa Hamilton. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal graf kecil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal graf kecil dalam latihan memeriksa Hamilton</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dimensi hitung terkait: permutasi siklis (n-1)! dan unsur sama terbagi faktorial</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal graf kecil, dibaca persis dalam pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Istilah penyusunnya — soal graf kecil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan memeriksa Hamilton. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: inklusi-eksklusi mengoreksi hitungan ganda himpunan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal graf kecil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal graf kecil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan memeriksa Hamilton yang memuat soal graf kecil: diketahui dan ditanyakan ditulis lebih dulu, pakem Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil diterapkan pada soal graf kecil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal graf kecil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal graf kecil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan memeriksa Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Soal graf sedang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal graf kecil meletakkan bekal bagi seluruh rangkaian latihan memeriksa Hamilton. Ke depan, hasilnya diteruskan ke "Soal graf sedang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Soal graf sedang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal graf sedang secara tepat dalam rangkaian latihan memeriksa Hamilton. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal graf sedang dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal graf sedang dalam latihan memeriksa Hamilton</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; kerangka kerja terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal graf sedang, dibaca persis dalam pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Istilah penyusunnya — soal graf sedang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan memeriksa Hamilton. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: inklusi-eksklusi mengoreksi hitungan ganda himpunan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal graf sedang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal graf sedang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan memeriksa Hamilton yang memuat soal graf sedang: diketahui dan ditanyakan ditulis lebih dulu, pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak diterapkan pada soal graf sedang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal graf sedang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal graf sedang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan memeriksa Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal graf kecil") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal graf kecil" sebagai bekal masuk; tanpa bekal itu, soal graf sedang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan memeriksa Hamilton. Pada akhir subbab, pembaca sanggup membedakan soal campuran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan memeriksa Hamilton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan memeriksa Hamilton</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; dimensi hitung terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti soal campuran sebagaimana dirumuskan pakem cabang Matematika Diskrit: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Unsur istilah yang menyusunnya (soal campuran) diurai lebih dulu, sebab kekeliruan pada latihan memeriksa Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur soal campuran diringkas oleh pakem cabang berikut: relasi rekurens karakteristik: akar kembar memberi suku n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi soal campuran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus soal campuran dari awal sampai akhir: rumusan soal, penerapan pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit pada soal campuran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data soal campuran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang soal campuran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan memeriksa Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal graf sedang") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal graf sedang" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil soal campuran sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan memeriksa Hamilton. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pembahasan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan memeriksa Hamilton</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; kerangka kerja terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pembahasan sebagaimana dirumuskan pakem cabang Matematika Diskrit: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Pembaca dikenalkan pada kosakata pokoknya — pembahasan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan memeriksa Hamilton, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pembahasan diringkas oleh pakem cabang berikut: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pembahasan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pembahasan dari awal sampai akhir: rumusan soal, penerapan pakem relasi rekurens karakteristik: akar kembar memberi suku n pada pembahasan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pembahasan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pembahasan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan memeriksa Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Latihan menelusuri simpul") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menelusuri simpul", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem kaidah pencacahan penjumlahan dan perkalian bertingkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pembahasan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pembahasan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan memeriksa Hamilton. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menelusuri simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menelusuri simpul secara tepat dalam rangkaian latihan memeriksa Hamilton. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menelusuri simpul — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menelusuri simpul dalam latihan memeriksa Hamilton</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; dimensi hitung terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menelusuri simpul, dibaca persis dalam pakem cabang Matematika Diskrit: kaidah pencacahan penjumlahan dan perkalian bertingkat. Unsur istilah yang menyusunnya (latihan menelusuri simpul) diurai lebih dulu, sebab kekeliruan pada latihan memeriksa Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menelusuri simpul.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menelusuri simpul, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan memeriksa Hamilton yang memuat latihan menelusuri simpul: diketahui dan ditanyakan ditulis lebih dulu, pakem relasi rekurens karakteristik: akar kembar memberi suku n diterapkan pada latihan menelusuri simpul baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menelusuri simpul diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menelusuri simpul, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan memeriksa Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pembahasan") dan subbab berikutnya ("Memeriksa kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, latihan menelusuri simpul kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kunjungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menelusuri simpul ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (formula Euler V-E+F = 2, kromatik, pohon n-1 sisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kunjungan secara tepat dalam rangkaian latihan memeriksa Hamilton. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kunjungan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kunjungan dalam latihan memeriksa Hamilton</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; kerangka kerja terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kunjungan, dibaca persis dalam pakem cabang Matematika Diskrit: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Unsur istilah yang menyusunnya (memeriksa kunjungan) diurai lebih dulu, sebab kekeliruan pada latihan memeriksa Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kaidah pencacahan penjumlahan dan perkalian bertingkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kunjungan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kunjungan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan memeriksa Hamilton yang memuat memeriksa kunjungan: diketahui dan ditanyakan ditulis lebih dulu, pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak diterapkan pada memeriksa kunjungan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kunjungan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kunjungan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan memeriksa Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menelusuri simpul") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menelusuri simpul" sebagai bekal masuk; tanpa bekal itu, memeriksa kunjungan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan memeriksa Hamilton untuk dipakai pada bab berikutnya, "Latihan menemukan siklus". Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem relasi rekurens karakteristik: akar kembar memberi suku n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan menemukan siklus</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui soal kecil; Soal sedang; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan menemukan siklus sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal kecil secara tepat dalam rangkaian latihan menemukan siklus. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal kecil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal kecil dalam latihan menemukan siklus</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; dimensi hitung terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal kecil dipahami mengikuti pakem cabang Matematika Diskrit — jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Istilah penyusunnya — soal kecil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan menemukan siklus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal kecil bertumpu pada pakem cabang ini: inklusi-eksklusi mengoreksi hitungan ganda himpunan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal kecil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan menemukan siklus diambil kasus yang memuat soal kecil, lalu soal kecil dikerjakan mengikuti pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal kecil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal kecil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan menemukan siklus. Ruang subbab berikutnya ("Soal sedang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal kecil meletakkan bekal bagi seluruh rangkaian latihan menemukan siklus. Ke depan, hasilnya diteruskan ke "Soal sedang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan latihan menemukan siklus dengan pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Soal sedang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal sedang secara tepat dalam rangkaian latihan menemukan siklus. Pada akhir subbab, pembaca sanggup membedakan soal sedang dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan menemukan siklus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal sedang dalam latihan menemukan siklus</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; kerangka kerja terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal sedang, dibaca persis dalam pakem cabang Matematika Diskrit: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Istilah penyusunnya — soal sedang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan menemukan siklus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal sedang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal sedang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan menemukan siklus yang memuat soal sedang: diketahui dan ditanyakan ditulis lebih dulu, pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak diterapkan pada soal sedang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal sedang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal sedang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan menemukan siklus. Ruang subbab sebelumnya ("Soal kecil") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal kecil" sebagai bekal masuk; tanpa bekal itu, soal sedang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan menemukan siklus. Pada akhir subbab, pembaca sanggup membedakan soal campuran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan menemukan siklus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan menemukan siklus</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; dimensi hitung terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal campuran dipahami mengikuti pakem cabang Matematika Diskrit — formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Pembaca dikenalkan pada kosakata pokoknya — soal campuran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan menemukan siklus, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal campuran bertumpu pada pakem cabang ini: permutasi siklis (n-1)! dan unsur sama terbagi faktorial. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal campuran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan menemukan siklus diambil kasus yang memuat soal campuran, lalu soal campuran dikerjakan mengikuti pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal campuran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal campuran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan menemukan siklus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal sedang") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal sedang" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan latihan menemukan siklus dengan pakem kaidah pencacahan penjumlahan dan perkalian bertingkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan menemukan siklus. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pembahasan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan menemukan siklus</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; kerangka kerja terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pembahasan, dibaca persis dalam pakem cabang Matematika Diskrit: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak. Pembaca dikenalkan pada kosakata pokoknya — pembahasan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan menemukan siklus, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pembahasan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pembahasan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan menemukan siklus yang memuat pembahasan: diketahui dan ditanyakan ditulis lebih dulu, pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi diterapkan pada pembahasan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pembahasan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pembahasan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan menemukan siklus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Memeriksa kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kunjungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kunjungan secara tepat dalam rangkaian latihan menemukan siklus. Pada akhir subbab, pembaca sanggup membedakan memeriksa kunjungan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan menemukan siklus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kunjungan dalam latihan menemukan siklus</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; dimensi hitung terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kunjungan, dibaca persis dalam pakem cabang Matematika Diskrit: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kunjungan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan menemukan siklus, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: inklusi-eksklusi mengoreksi hitungan ganda himpunan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kunjungan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kunjungan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan menemukan siklus yang memuat memeriksa kunjungan: diketahui dan ditanyakan ditulis lebih dulu, pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi diterapkan pada memeriksa kunjungan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kunjungan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kunjungan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan menemukan siklus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, memeriksa kunjungan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan menemukan siklus untuk dipakai pada bab berikutnya, "Soal cerita rute kunjungan". Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita rute kunjungan</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui membaca data kota; Memeriksa; Menyusun rute; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan soal cerita rute kunjungan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data kota</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca data kota secara tepat dalam rangkaian soal cerita rute kunjungan. Pada akhir subbab, pembaca sanggup membedakan membaca data kota dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita rute kunjungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data kota dalam soal cerita rute kunjungan</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dimensi hitung terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah membaca data kota, dibaca persis dalam pakem cabang Matematika Diskrit: kaidah pencacahan penjumlahan dan perkalian bertingkat. Pembaca dikenalkan pada kosakata pokoknya — membaca data kota — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita rute kunjungan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks membaca data kota.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada membaca data kota, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita rute kunjungan yang memuat membaca data kota: diketahui dan ditanyakan ditulis lebih dulu, pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit diterapkan pada membaca data kota baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada membaca data kota diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada membaca data kota, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita rute kunjungan. Ruang subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca data kota meletakkan bekal bagi seluruh rangkaian soal cerita rute kunjungan. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada membaca data kota ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian soal cerita rute kunjungan. Pada akhir subbab, pembaca sanggup membedakan memeriksa dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita rute kunjungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam soal cerita rute kunjungan</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; kerangka kerja terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa, dibaca persis dalam pakem cabang Matematika Diskrit: permutasi siklis (n-1)! dan unsur sama terbagi faktorial. Unsur istilah yang menyusunnya (memeriksa) diurai lebih dulu, sebab kekeliruan pada soal cerita rute kunjungan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita rute kunjungan yang memuat memeriksa: diketahui dan ditanyakan ditulis lebih dulu, pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak diterapkan pada memeriksa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita rute kunjungan. Ruang subbab sebelumnya ("Membaca data kota") dan subbab berikutnya ("Menyusun rute") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca data kota" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyusun rute", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyusun rute</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun rute secara tepat dalam rangkaian soal cerita rute kunjungan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyusun rute — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun rute dalam soal cerita rute kunjungan</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; dimensi hitung terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyusun rute dipahami mengikuti pakem cabang Matematika Diskrit — Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100. Pembaca dikenalkan pada kosakata pokoknya — menyusun rute — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita rute kunjungan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyusun rute bertumpu pada pakem cabang ini: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyusun rute dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi soal cerita rute kunjungan diambil kasus yang memuat menyusun rute, lalu menyusun rute dikerjakan mengikuti pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyusun rute dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyusun rute harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita rute kunjungan. Ruang subbab sebelumnya ("Memeriksa") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, menyusun rute kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan soal cerita rute kunjungan dengan pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyusun rute, kekeliruan khas pembaca adalah tertukar antara menyusun rute dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian soal cerita rute kunjungan. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita rute kunjungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam soal cerita rute kunjungan</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; kerangka kerja terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Matematika Diskrit: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita rute kunjungan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita rute kunjungan yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita rute kunjungan. Ruang subbab sebelumnya ("Menyusun rute") dan subbab berikutnya ("Mencatat siklus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun rute" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat siklus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat siklus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat siklus secara tepat dalam rangkaian soal cerita rute kunjungan. Pada akhir subbab, pembaca sanggup membedakan mencatat siklus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita rute kunjungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat siklus dalam soal cerita rute kunjungan</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; dimensi hitung terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat siklus, dibaca persis dalam pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Unsur istilah yang menyusunnya (mencatat siklus) diurai lebih dulu, sebab kekeliruan pada soal cerita rute kunjungan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: inklusi-eksklusi mengoreksi hitungan ganda himpunan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat siklus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat siklus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita rute kunjungan yang memuat mencatat siklus: diketahui dan ditanyakan ditulis lebih dulu, pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi diterapkan pada mencatat siklus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat siklus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat siklus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita rute kunjungan. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat siklus kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal soal cerita rute kunjungan untuk dipakai pada bab berikutnya, "Menaksir banyak siklus". Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir banyak siklus</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui contoh pembanding; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan menaksir banyak siklus sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pembanding secara tepat dalam rangkaian menaksir banyak siklus. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh pembanding — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pembanding dalam menaksir banyak siklus</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; dimensi hitung terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh pembanding sebagaimana dirumuskan pakem cabang Matematika Diskrit: permutasi siklis (n-1)! dan unsur sama terbagi faktorial. Istilah penyusunnya — contoh pembanding — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menaksir banyak siklus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh pembanding diringkas oleh pakem cabang berikut: relasi rekurens karakteristik: akar kembar memberi suku n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh pembanding pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh pembanding dari awal sampai akhir: rumusan soal, penerapan pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan pada contoh pembanding, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh pembanding yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh pembanding dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir banyak siklus dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh pembanding meletakkan bekal bagi seluruh rangkaian menaksir banyak siklus. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh pembanding sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian menaksir banyak siklus. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menaksir banyak siklus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam menaksir banyak siklus</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; kerangka kerja terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Matematika Diskrit: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir banyak siklus, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir banyak siklus yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem relasi rekurens karakteristik: akar kembar memberi suku n diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir banyak siklus. Ruang subbab sebelumnya ("Contoh pembanding") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pembanding" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem kaidah pencacahan penjumlahan dan perkalian bertingkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian menaksir banyak siklus. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menaksir banyak siklus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam menaksir banyak siklus</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; dimensi hitung terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Matematika Diskrit — permutasi siklis (n-1)! dan unsur sama terbagi faktorial. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada menaksir banyak siklus umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir banyak siklus diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir banyak siklus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan menaksir banyak siklus dengan pakem relasi rekurens karakteristik: akar kembar memberi suku n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian menaksir banyak siklus. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam menaksir banyak siklus</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; kerangka kerja terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Matematika Diskrit — permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir banyak siklus, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir banyak siklus diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir banyak siklus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menelusuri simpul") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menelusuri simpul", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan menaksir banyak siklus dengan pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat hasil, kekeliruan khas pembaca adalah tertukar antara mencatat hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menelusuri simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menelusuri simpul secara tepat dalam rangkaian menaksir banyak siklus. Pada akhir subbab, pembaca sanggup membedakan latihan menelusuri simpul dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menaksir banyak siklus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menelusuri simpul dalam menaksir banyak siklus</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; dimensi hitung terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menelusuri simpul sebagaimana dirumuskan pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Unsur istilah yang menyusunnya (latihan menelusuri simpul) diurai lebih dulu, sebab kekeliruan pada menaksir banyak siklus umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menelusuri simpul diringkas oleh pakem cabang berikut: inklusi-eksklusi mengoreksi hitungan ganda himpunan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menelusuri simpul pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menelusuri simpul dari awal sampai akhir: rumusan soal, penerapan pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan pada latihan menelusuri simpul, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menelusuri simpul yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menelusuri simpul dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir banyak siklus. Ruang subbab sebelumnya ("Mencatat hasil") dan subbab berikutnya ("Memeriksa kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menelusuri simpul kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kunjungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menelusuri simpul sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kunjungan secara tepat dalam rangkaian menaksir banyak siklus. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kunjungan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kunjungan dalam menaksir banyak siklus</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; kerangka kerja terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kunjungan dipahami mengikuti pakem cabang Matematika Diskrit — relasi rekurens karakteristik: akar kembar memberi suku n. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kunjungan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir banyak siklus, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kunjungan bertumpu pada pakem cabang ini: kaidah pencacahan penjumlahan dan perkalian bertingkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kunjungan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir banyak siklus diambil kasus yang memuat memeriksa kunjungan, lalu memeriksa kunjungan dikerjakan mengikuti pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kunjungan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kunjungan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir banyak siklus. Ruang subbab sebelumnya ("Latihan menelusuri simpul") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menelusuri simpul" sebagai bekal masuk; tanpa bekal itu, memeriksa kunjungan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal menaksir banyak siklus untuk dipakai pada bab berikutnya, "Gabungan Hamilton". Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan menaksir banyak siklus dengan pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan Hamilton</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui membaca graf; Memeriksa syarat; Menyusun siklus; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gabungan Hamilton sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca graf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca graf secara tepat dalam rangkaian gabungan Hamilton. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai membaca graf — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca graf dalam gabungan Hamilton</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dimensi hitung terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membaca graf sebagaimana dirumuskan pakem cabang Matematika Diskrit: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi. Istilah penyusunnya — membaca graf — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gabungan Hamilton. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membaca graf diringkas oleh pakem cabang berikut: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi membaca graf pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus membaca graf dari awal sampai akhir: rumusan soal, penerapan pakem relasi rekurens karakteristik: akar kembar memberi suku n pada membaca graf, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data membaca graf yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang membaca graf dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gabungan Hamilton. Ruang subbab berikutnya ("Memeriksa syarat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca graf meletakkan bekal bagi seluruh rangkaian gabungan Hamilton. Ke depan, hasilnya diteruskan ke "Memeriksa syarat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membaca graf sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada membaca graf rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gabungan Hamilton. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa syarat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa syarat secara tepat dalam rangkaian gabungan Hamilton. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa syarat tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa syarat dalam gabungan Hamilton</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; kerangka kerja terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa syarat sebagaimana dirumuskan pakem cabang Matematika Diskrit: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Unsur istilah yang menyusunnya (memeriksa syarat) diurai lebih dulu, sebab kekeliruan pada gabungan Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa syarat diringkas oleh pakem cabang berikut: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa syarat pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa syarat dari awal sampai akhir: rumusan soal, penerapan pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi pada memeriksa syarat, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa syarat yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa syarat dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gabungan Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Membaca graf") dan subbab berikutnya ("Menyusun siklus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca graf" sebagai bekal masuk; tanpa bekal itu, memeriksa syarat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyusun siklus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa syarat sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Menyusun siklus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun siklus secara tepat dalam rangkaian gabungan Hamilton. Pada akhir subbab, pembaca sanggup membedakan menyusun siklus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gabungan Hamilton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun siklus dalam gabungan Hamilton</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; dimensi hitung terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyusun siklus, dibaca persis dalam pakem cabang Matematika Diskrit: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi. Istilah penyusunnya — menyusun siklus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gabungan Hamilton. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: relasi rekurens karakteristik: akar kembar memberi suku n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyusun siklus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyusun siklus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gabungan Hamilton yang memuat menyusun siklus: diketahui dan ditanyakan ditulis lebih dulu, pakem permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak diterapkan pada menyusun siklus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyusun siklus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyusun siklus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gabungan Hamilton. Ruang subbab sebelumnya ("Memeriksa syarat") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa syarat" sebagai bekal masuk; tanpa bekal itu, menyusun siklus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyusun siklus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (relasi rekurens karakteristik: akar kembar memberi suku n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian gabungan Hamilton. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam gabungan Hamilton</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; kerangka kerja terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Matematika Diskrit — inklusi-eksklusi mengoreksi hitungan ganda himpunan. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gabungan Hamilton. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gabungan Hamilton diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gabungan Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyusun siklus") dan subbab berikutnya ("Memeriksa kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun siklus" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kunjungan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan gabungan Hamilton dengan pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kunjungan secara tepat dalam rangkaian gabungan Hamilton. Pada akhir subbab, pembaca sanggup membedakan memeriksa kunjungan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gabungan Hamilton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kunjungan dalam gabungan Hamilton</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; dimensi hitung terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kunjungan sebagaimana dirumuskan pakem cabang Matematika Diskrit: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Unsur istilah yang menyusunnya (memeriksa kunjungan) diurai lebih dulu, sebab kekeliruan pada gabungan Hamilton umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kunjungan diringkas oleh pakem cabang berikut: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kunjungan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kunjungan dari awal sampai akhir: rumusan soal, penerapan pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi pada memeriksa kunjungan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kunjungan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kunjungan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gabungan Hamilton dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, memeriksa kunjungan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gabungan Hamilton untuk dipakai pada bab berikutnya, "Kajian kasus rute antar kecamatan". Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kunjungan sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus rute antar kecamatan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Jalur dan Siklus Hamilton" (Bidang Matematika, cabang Matematika Diskrit, kelompok 04. Teori Graf Dasar). Isi bab bergerak melalui membaca peta; Menyusun rute; Memeriksa; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kajian kasus rute antar kecamatan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca peta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca peta secara tepat dalam rangkaian kajian kasus rute antar kecamatan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai membaca peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca peta dalam kajian kasus rute antar kecamatan</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; dimensi hitung terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membaca peta sebagaimana dirumuskan pakem cabang Matematika Diskrit: relasi rekurens karakteristik: akar kembar memberi suku n. Unsur istilah yang menyusunnya (membaca peta) diurai lebih dulu, sebab kekeliruan pada kajian kasus rute antar kecamatan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membaca peta diringkas oleh pakem cabang berikut: kaidah pencacahan penjumlahan dan perkalian bertingkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi membaca peta pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus membaca peta dari awal sampai akhir: rumusan soal, penerapan pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi pada membaca peta, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data membaca peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang membaca peta dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus rute antar kecamatan. Ruang subbab berikutnya ("Menyusun rute") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca peta meletakkan bekal bagi seluruh rangkaian kajian kasus rute antar kecamatan. Ke depan, hasilnya diteruskan ke "Menyusun rute", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem inklusi-eksklusi mengoreksi hitungan ganda himpunan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membaca peta sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun rute</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun rute secara tepat dalam rangkaian kajian kasus rute antar kecamatan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyusun rute — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun rute dalam kajian kasus rute antar kecamatan</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; kerangka kerja terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyusun rute, dibaca persis dalam pakem cabang Matematika Diskrit: inklusi-eksklusi mengoreksi hitungan ganda himpunan. Unsur istilah yang menyusunnya (menyusun rute) diurai lebih dulu, sebab kekeliruan pada kajian kasus rute antar kecamatan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyusun rute.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyusun rute, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus rute antar kecamatan yang memuat menyusun rute: diketahui dan ditanyakan ditulis lebih dulu, pakem Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100 diterapkan pada menyusun rute baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyusun rute diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyusun rute, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus rute antar kecamatan. Ruang subbab sebelumnya ("Membaca peta") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca peta" sebagai bekal masuk; tanpa bekal itu, menyusun rute kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Matematika Diskrit, pokok ini bertumpu pada pakem relasi rekurens karakteristik: akar kembar memberi suku n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyusun rute ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian kajian kasus rute antar kecamatan. Pada akhir subbab, pembaca sanggup membedakan memeriksa dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kajian kasus rute antar kecamatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam kajian kasus rute antar kecamatan</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; dimensi hitung terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa sebagaimana dirumuskan pakem cabang Matematika Diskrit: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak. Pembaca dikenalkan pada kosakata pokoknya — memeriksa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus rute antar kecamatan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa diringkas oleh pakem cabang berikut: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa dari awal sampai akhir: rumusan soal, penerapan pakem relasi rekurens karakteristik: akar kembar memberi suku n pada memeriksa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus rute antar kecamatan. Ruang subbab sebelumnya ("Menyusun rute") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun rute" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem kaidah pencacahan penjumlahan dan perkalian bertingkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian kajian kasus rute antar kecamatan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam kajian kasus rute antar kecamatan</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; kerangka kerja terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Matematika Diskrit: kaidah pencacahan penjumlahan dan perkalian bertingkat. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus rute antar kecamatan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: relasi rekurens karakteristik: akar kembar memberi suku n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem permutasi siklis (n-1)! dan unsur sama terbagi faktorial pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus rute antar kecamatan. Ruang subbab sebelumnya ("Memeriksa") dan subbab berikutnya ("Mencatat siklus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat siklus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Matematika Diskrit ditopang oleh pakem formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat siklus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat siklus secara tepat dalam rangkaian kajian kasus rute antar kecamatan. Pada akhir subbab, pembaca sanggup membedakan mencatat siklus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kajian kasus rute antar kecamatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat siklus dalam kajian kasus rute antar kecamatan</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; dimensi hitung terkait: permutasi siklis (n-1)! dan unsur sama terbagi faktorial</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat siklus dipahami mengikuti pakem cabang Matematika Diskrit — Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan. Pembaca dikenalkan pada kosakata pokoknya — mencatat siklus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus rute antar kecamatan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat siklus bertumpu pada pakem cabang ini: relasi rekurens karakteristik: akar kembar memberi suku n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat siklus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus rute antar kecamatan diambil kasus yang memuat mencatat siklus, lalu mencatat siklus dikerjakan mengikuti pakem jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat siklus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat siklus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus rute antar kecamatan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat siklus kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok 04. Teori Graf Dasar. Dalam susunan cabang Matematika Diskrit, subbab ini menempati simpul yang menghubungkan kajian kasus rute antar kecamatan dengan pakem kaidah pencacahan penjumlahan dan perkalian bertingkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
