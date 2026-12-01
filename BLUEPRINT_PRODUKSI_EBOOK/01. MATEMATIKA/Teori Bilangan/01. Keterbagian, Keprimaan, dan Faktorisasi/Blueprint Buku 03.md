<h1>Algoritma Euclid dan Identitas Bezout</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> algoritma Euclid dan lanjutannya, identitas Bezout, FPB-KPK sebagai struktur teoritis, serta invers modular; perhitungan FPB/KPK sekolahnya menjadi milik cabang Aritmatika Buku 11, penerapan kripto faktorisasi (RSA) menjadi milik cabang Aljabar Buku 35, faktorisasi bilangan besar komputasionalnya menjadi milik cabang Ilmu Komputer.</p>

<details>
<summary><h2>Bab 1: Gagasan algoritma Euclid</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui pembagian berulang sampai sisa nol; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gagasan algoritma Euclid sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pembagian berulang sampai sisa nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembagian berulang sampai sisa nol secara tepat dalam rangkaian gagasan algoritma Euclid. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pembagian berulang sampai sisa nol dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembagian berulang sampai sisa nol dalam gagasan algoritma Euclid</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; dimensi hitung terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pembagian berulang sampai sisa nol dipahami mengikuti pakem cabang Teori Bilangan — algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (pembagian berulang sampai sisa nol) diurai lebih dulu, sebab kekeliruan pada gagasan algoritma Euclid umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pembagian berulang sampai sisa nol bertumpu pada pakem cabang ini: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pembagian berulang sampai sisa nol dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan algoritma Euclid diambil kasus yang memuat pembagian berulang sampai sisa nol, lalu pembagian berulang sampai sisa nol dikerjakan mengikuti pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pembagian berulang sampai sisa nol dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pembagian berulang sampai sisa nol harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan algoritma Euclid dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pembagian berulang sampai sisa nol meletakkan bekal bagi seluruh rangkaian gagasan algoritma Euclid. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan gagasan algoritma Euclid dengan pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian gagasan algoritma Euclid. Pada akhir subbab, pembaca sanggup membedakan contoh kasus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan algoritma Euclid.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam gagasan algoritma Euclid</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; kerangka kerja terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan algoritma Euclid. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan algoritma Euclid. Ruang subbab sebelumnya ("Pembagian berulang sampai sisa nol") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembagian berulang sampai sisa nol" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem pseudoprima Carmichael 561 dan uji Fermat basis a; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh kasus rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gagasan algoritma Euclid. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian gagasan algoritma Euclid. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan algoritma Euclid.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam gagasan algoritma Euclid</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; dimensi hitung terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada gagasan algoritma Euclid umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: pseudoprima Carmichael 561 dan uji Fermat basis a. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan algoritma Euclid yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan algoritma Euclid. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem resiprositas kuadratik lemma Gauss dan jacobi komposit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pseudoprima Carmichael 561 dan uji Fermat basis a); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian gagasan algoritma Euclid. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam gagasan algoritma Euclid</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; kerangka kerja terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gagasan algoritma Euclid, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan algoritma Euclid diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan algoritma Euclid. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menjalankan Euclid", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan gagasan algoritma Euclid dengan pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan, kekeliruan khas pembaca adalah tertukar antara menyimpulkan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menjalankan Euclid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menjalankan Euclid secara tepat dalam rangkaian gagasan algoritma Euclid. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menjalankan Euclid — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menjalankan Euclid dalam gagasan algoritma Euclid</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); dimensi hitung terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menjalankan Euclid dipahami mengikuti pakem cabang Teori Bilangan — algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (latihan menjalankan Euclid) diurai lebih dulu, sebab kekeliruan pada gagasan algoritma Euclid umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menjalankan Euclid bertumpu pada pakem cabang ini: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menjalankan Euclid dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan algoritma Euclid diambil kasus yang memuat latihan menjalankan Euclid, lalu latihan menjalankan Euclid dikerjakan mengikuti pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menjalankan Euclid dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menjalankan Euclid harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan algoritma Euclid. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kombinasi Bezout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, latihan menjalankan Euclid kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kombinasi Bezout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan gagasan algoritma Euclid dengan pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kombinasi Bezout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kombinasi Bezout secara tepat dalam rangkaian gagasan algoritma Euclid. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kombinasi Bezout — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kombinasi Bezout dalam gagasan algoritma Euclid</li>
    <li>Kerangka: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; kerangka kerja terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kombinasi Bezout sebagaimana dirumuskan pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (memeriksa kombinasi Bezout) diurai lebih dulu, sebab kekeliruan pada gagasan algoritma Euclid umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kombinasi Bezout diringkas oleh pakem cabang berikut: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kombinasi Bezout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kombinasi Bezout dari awal sampai akhir: rumusan soal, penerapan pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange pada memeriksa kombinasi Bezout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kombinasi Bezout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kombinasi Bezout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan algoritma Euclid dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menjalankan Euclid" sebagai bekal masuk; tanpa bekal itu, memeriksa kombinasi Bezout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gagasan algoritma Euclid untuk dipakai pada bab berikutnya, "Langkah algoritma Euclid". Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kombinasi Bezout sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Langkah algoritma Euclid</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh dua bilangan; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan langkah algoritma Euclid sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh dua bilangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh dua bilangan secara tepat dalam rangkaian langkah algoritma Euclid. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh dua bilangan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh dua bilangan dalam langkah algoritma Euclid</li>
    <li>Kerangka: akar primitif, indeks log diskret, dan periode desimal = ordo 10; dimensi hitung terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh dua bilangan, dibaca persis dalam pakem cabang Teori Bilangan: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Unsur istilah yang menyusunnya (contoh dua bilangan) diurai lebih dulu, sebab kekeliruan pada langkah algoritma Euclid umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh dua bilangan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh dua bilangan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang langkah algoritma Euclid yang memuat contoh dua bilangan: diketahui dan ditanyakan ditulis lebih dulu, pakem resiprositas kuadratik lemma Gauss dan jacobi komposit diterapkan pada contoh dua bilangan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh dua bilangan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh dua bilangan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam langkah algoritma Euclid. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh dua bilangan meletakkan bekal bagi seluruh rangkaian langkah algoritma Euclid. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh dua bilangan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian langkah algoritma Euclid. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam langkah algoritma Euclid</li>
    <li>Kerangka: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); kerangka kerja terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Teori Bilangan — algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam langkah algoritma Euclid. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi langkah algoritma Euclid diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini langkah algoritma Euclid dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh dua bilangan") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh dua bilangan" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan langkah algoritma Euclid dengan pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian langkah algoritma Euclid. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam langkah algoritma Euclid</li>
    <li>Kerangka: resiprositas kuadratik lemma Gauss dan jacobi komposit; dimensi hitung terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di langkah algoritma Euclid, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi langkah algoritma Euclid diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam langkah algoritma Euclid. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan langkah algoritma Euclid dengan pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian langkah algoritma Euclid. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam langkah algoritma Euclid</li>
    <li>Kerangka: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; kerangka kerja terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada langkah algoritma Euclid umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam langkah algoritma Euclid. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kombinasi Bezout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kombinasi Bezout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kombinasi Bezout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kombinasi Bezout secara tepat dalam rangkaian langkah algoritma Euclid. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kombinasi Bezout tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kombinasi Bezout dalam langkah algoritma Euclid</li>
    <li>Kerangka: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; dimensi hitung terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kombinasi Bezout dipahami mengikuti pakem cabang Teori Bilangan — algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Istilah penyusunnya — memeriksa kombinasi Bezout — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam langkah algoritma Euclid. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kombinasi Bezout bertumpu pada pakem cabang ini: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kombinasi Bezout dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi langkah algoritma Euclid diambil kasus yang memuat memeriksa kombinasi Bezout, lalu memeriksa kombinasi Bezout dikerjakan mengikuti pakem pseudoprima Carmichael 561 dan uji Fermat basis a sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kombinasi Bezout dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kombinasi Bezout harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini langkah algoritma Euclid dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kombinasi Bezout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal langkah algoritma Euclid untuk dipakai pada bab berikutnya, "Algoritma Euclid lanjutan". Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan langkah algoritma Euclid dengan pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa kombinasi Bezout, kekeliruan khas pembaca adalah tertukar antara memeriksa kombinasi Bezout dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Algoritma Euclid lanjutan</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh bilangan besar; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan algoritma Euclid lanjutan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh bilangan besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh bilangan besar secara tepat dalam rangkaian algoritma Euclid lanjutan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh bilangan besar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh bilangan besar dalam algoritma Euclid lanjutan</li>
    <li>Kerangka: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; dimensi hitung terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh bilangan besar sebagaimana dirumuskan pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (contoh bilangan besar) diurai lebih dulu, sebab kekeliruan pada algoritma Euclid lanjutan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh bilangan besar diringkas oleh pakem cabang berikut: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh bilangan besar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh bilangan besar dari awal sampai akhir: rumusan soal, penerapan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) pada contoh bilangan besar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh bilangan besar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh bilangan besar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam algoritma Euclid lanjutan. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh bilangan besar meletakkan bekal bagi seluruh rangkaian algoritma Euclid lanjutan. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh bilangan besar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian algoritma Euclid lanjutan. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam algoritma Euclid lanjutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam algoritma Euclid lanjutan</li>
    <li>Kerangka: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; kerangka kerja terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Teori Bilangan — algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada algoritma Euclid lanjutan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi algoritma Euclid lanjutan diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam algoritma Euclid lanjutan. Ruang subbab sebelumnya ("Contoh bilangan besar") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh bilangan besar" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan algoritma Euclid lanjutan dengan pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa hasil, kekeliruan khas pembaca adalah tertukar antara memeriksa hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian algoritma Euclid lanjutan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam algoritma Euclid lanjutan</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; dimensi hitung terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam algoritma Euclid lanjutan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi algoritma Euclid lanjutan diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem resiprositas kuadratik lemma Gauss dan jacobi komposit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam algoritma Euclid lanjutan. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan algoritma Euclid lanjutan dengan pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian algoritma Euclid lanjutan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam algoritma Euclid lanjutan</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; kerangka kerja terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di algoritma Euclid lanjutan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: resiprositas kuadratik lemma Gauss dan jacobi komposit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam algoritma Euclid lanjutan. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menjalankan Euclid", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menjalankan Euclid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menjalankan Euclid secara tepat dalam rangkaian algoritma Euclid lanjutan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menjalankan Euclid — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menjalankan Euclid dalam algoritma Euclid lanjutan</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; dimensi hitung terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menjalankan Euclid sebagaimana dirumuskan pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (latihan menjalankan Euclid) diurai lebih dulu, sebab kekeliruan pada algoritma Euclid lanjutan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menjalankan Euclid diringkas oleh pakem cabang berikut: pseudoprima Carmichael 561 dan uji Fermat basis a. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menjalankan Euclid pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menjalankan Euclid dari awal sampai akhir: rumusan soal, penerapan pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M pada latihan menjalankan Euclid, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menjalankan Euclid yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menjalankan Euclid dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam algoritma Euclid lanjutan. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menjalankan Euclid kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal algoritma Euclid lanjutan untuk dipakai pada bab berikutnya, "Identitas Bezout". Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menjalankan Euclid sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menjalankan Euclid rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam algoritma Euclid lanjutan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pseudoprima Carmichael 561 dan uji Fermat basis a, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Identitas Bezout</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui FPB sebagai kombinasi linier; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan identitas Bezout sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. FPB sebagai kombinasi linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FPB sebagai kombinasi linier secara tepat dalam rangkaian identitas Bezout. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil FPB sebagai kombinasi linier dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok FPB sebagai kombinasi linier dalam identitas Bezout</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; dimensi hitung terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FPB sebagai kombinasi linier, dibaca persis dalam pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Istilah penyusunnya — FPB sebagai kombinasi linier — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam identitas Bezout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FPB sebagai kombinasi linier.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FPB sebagai kombinasi linier, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang identitas Bezout yang memuat FPB sebagai kombinasi linier: diketahui dan ditanyakan ditulis lebih dulu, pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell diterapkan pada FPB sebagai kombinasi linier baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FPB sebagai kombinasi linier diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FPB sebagai kombinasi linier, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam identitas Bezout. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, FPB sebagai kombinasi linier meletakkan bekal bagi seluruh rangkaian identitas Bezout. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada FPB sebagai kombinasi linier ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (akar primitif, indeks log diskret, dan periode desimal = ordo 10); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian identitas Bezout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kasus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam identitas Bezout</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); kerangka kerja terkait: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Teori Bilangan — pseudoprima Carmichael 561 dan uji Fermat basis a. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam identitas Bezout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: resiprositas kuadratik lemma Gauss dan jacobi komposit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi identitas Bezout diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam identitas Bezout. Ruang subbab sebelumnya ("FPB sebagai kombinasi linier") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "FPB sebagai kombinasi linier" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan identitas Bezout dengan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian identitas Bezout. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam identitas Bezout</li>
    <li>Kerangka: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; dimensi hitung terkait: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Teori Bilangan: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam identitas Bezout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: resiprositas kuadratik lemma Gauss dan jacobi komposit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem pseudoprima Carmichael 561 dan uji Fermat basis a pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam identitas Bezout. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian identitas Bezout. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam identitas Bezout</li>
    <li>Kerangka: akar primitif, indeks log diskret, dan periode desimal = ordo 10; kerangka kerja terkait: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Teori Bilangan: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam identitas Bezout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang identitas Bezout yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem resiprositas kuadratik lemma Gauss dan jacobi komposit diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam identitas Bezout. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menjalankan Euclid", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menjalankan Euclid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menjalankan Euclid secara tepat dalam rangkaian identitas Bezout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menjalankan Euclid — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menjalankan Euclid dalam identitas Bezout</li>
    <li>Kerangka: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); dimensi hitung terkait: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menjalankan Euclid dipahami mengikuti pakem cabang Teori Bilangan — parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange. Istilah penyusunnya — latihan menjalankan Euclid — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam identitas Bezout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menjalankan Euclid bertumpu pada pakem cabang ini: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menjalankan Euclid dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi identitas Bezout diambil kasus yang memuat latihan menjalankan Euclid, lalu latihan menjalankan Euclid dikerjakan mengikuti pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menjalankan Euclid dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menjalankan Euclid harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam identitas Bezout. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kombinasi Bezout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, latihan menjalankan Euclid kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kombinasi Bezout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan identitas Bezout dengan pakem pseudoprima Carmichael 561 dan uji Fermat basis a; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kombinasi Bezout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kombinasi Bezout secara tepat dalam rangkaian identitas Bezout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kombinasi Bezout — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kombinasi Bezout dalam identitas Bezout</li>
    <li>Kerangka: resiprositas kuadratik lemma Gauss dan jacobi komposit; kerangka kerja terkait: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kombinasi Bezout dipahami mengikuti pakem cabang Teori Bilangan — algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (memeriksa kombinasi Bezout) diurai lebih dulu, sebab kekeliruan pada identitas Bezout umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kombinasi Bezout bertumpu pada pakem cabang ini: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kombinasi Bezout dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi identitas Bezout diambil kasus yang memuat memeriksa kombinasi Bezout, lalu memeriksa kombinasi Bezout dikerjakan mengikuti pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kombinasi Bezout dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kombinasi Bezout harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam identitas Bezout. Ruang subbab sebelumnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menjalankan Euclid" sebagai bekal masuk; tanpa bekal itu, memeriksa kombinasi Bezout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal identitas Bezout untuk dipakai pada bab berikutnya, "Mencari koefisien Bezout". Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan identitas Bezout dengan pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa kombinasi Bezout, kekeliruan khas pembaca adalah tertukar antara memeriksa kombinasi Bezout dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Mencari koefisien Bezout</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui penelusuran balik; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mencari koefisien Bezout sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penelusuran balik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penelusuran balik secara tepat dalam rangkaian mencari koefisien Bezout. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil penelusuran balik dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penelusuran balik dalam mencari koefisien Bezout</li>
    <li>Kerangka: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; dimensi hitung terkait: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penelusuran balik dipahami mengikuti pakem cabang Teori Bilangan — kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Istilah penyusunnya — penelusuran balik — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mencari koefisien Bezout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penelusuran balik bertumpu pada pakem cabang ini: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penelusuran balik dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mencari koefisien Bezout diambil kasus yang memuat penelusuran balik, lalu penelusuran balik dikerjakan mengikuti pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penelusuran balik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penelusuran balik harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mencari koefisien Bezout. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, penelusuran balik meletakkan bekal bagi seluruh rangkaian mencari koefisien Bezout. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan mencari koefisien Bezout dengan pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian mencari koefisien Bezout. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kasus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam mencari koefisien Bezout</li>
    <li>Kerangka: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; kerangka kerja terkait: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada mencari koefisien Bezout umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mencari koefisien Bezout yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mencari koefisien Bezout. Ruang subbab sebelumnya ("Penelusuran balik") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penelusuran balik" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian mencari koefisien Bezout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam mencari koefisien Bezout</li>
    <li>Kerangka: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; dimensi hitung terkait: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Teori Bilangan: resiprositas kuadratik lemma Gauss dan jacobi komposit. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada mencari koefisien Bezout umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mencari koefisien Bezout. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mencari koefisien Bezout. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian mencari koefisien Bezout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam mencari koefisien Bezout</li>
    <li>Kerangka: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; kerangka kerja terkait: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — resiprositas kuadratik lemma Gauss dan jacobi komposit. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mencari koefisien Bezout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mencari koefisien Bezout diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mencari koefisien Bezout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Memeriksa kombinasi Bezout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kombinasi Bezout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan mencari koefisien Bezout dengan pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan, kekeliruan khas pembaca adalah tertukar antara menyimpulkan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kombinasi Bezout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kombinasi Bezout secara tepat dalam rangkaian mencari koefisien Bezout. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kombinasi Bezout tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kombinasi Bezout dalam mencari koefisien Bezout</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; dimensi hitung terkait: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kombinasi Bezout sebagaimana dirumuskan pakem cabang Teori Bilangan: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Unsur istilah yang menyusunnya (memeriksa kombinasi Bezout) diurai lebih dulu, sebab kekeliruan pada mencari koefisien Bezout umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kombinasi Bezout diringkas oleh pakem cabang berikut: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kombinasi Bezout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kombinasi Bezout dari awal sampai akhir: rumusan soal, penerapan pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) pada memeriksa kombinasi Bezout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kombinasi Bezout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kombinasi Bezout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mencari koefisien Bezout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, memeriksa kombinasi Bezout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mencari koefisien Bezout untuk dipakai pada bab berikutnya, "Koefisien Bezout tidak tunggal". Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kombinasi Bezout sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa kombinasi Bezout rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mencari koefisien Bezout. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Koefisien Bezout tidak tunggal</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan koefisien Bezout tidak tunggal sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian koefisien Bezout tidak tunggal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kasus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam koefisien Bezout tidak tunggal</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; dimensi hitung terkait: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam koefisien Bezout tidak tunggal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini koefisien Bezout tidak tunggal dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian koefisien Bezout tidak tunggal. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian koefisien Bezout tidak tunggal. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam koefisien Bezout tidak tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam koefisien Bezout tidak tunggal</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; kerangka kerja terkait: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Teori Bilangan — algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada koefisien Bezout tidak tunggal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi koefisien Bezout tidak tunggal diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam koefisien Bezout tidak tunggal. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan koefisien Bezout tidak tunggal dengan pakem resiprositas kuadratik lemma Gauss dan jacobi komposit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa hasil, kekeliruan khas pembaca adalah tertukar antara memeriksa hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian koefisien Bezout tidak tunggal. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam koefisien Bezout tidak tunggal</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; dimensi hitung terkait: faktorisasi prima unik dan Euclid-Bezout substitusi mundur</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam koefisien Bezout tidak tunggal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi koefisien Bezout tidak tunggal diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam koefisien Bezout tidak tunggal. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan koefisien Bezout tidak tunggal dengan pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian koefisien Bezout tidak tunggal. Pada akhir subbab, pembaca sanggup membedakan mencatat hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam koefisien Bezout tidak tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam koefisien Bezout tidak tunggal</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); kerangka kerja terkait: faktorisasi prima unik dan Euclid-Bezout substitusi mundur</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Teori Bilangan: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di koefisien Bezout tidak tunggal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang koefisien Bezout tidak tunggal yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam koefisien Bezout tidak tunggal. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menjalankan Euclid", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mencatat hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menjalankan Euclid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menjalankan Euclid secara tepat dalam rangkaian koefisien Bezout tidak tunggal. Pada akhir subbab, pembaca sanggup membedakan latihan menjalankan Euclid dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam koefisien Bezout tidak tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menjalankan Euclid dalam koefisien Bezout tidak tunggal</li>
    <li>Kerangka: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; dimensi hitung terkait: faktorisasi prima unik dan Euclid-Bezout substitusi mundur</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menjalankan Euclid sebagaimana dirumuskan pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (latihan menjalankan Euclid) diurai lebih dulu, sebab kekeliruan pada koefisien Bezout tidak tunggal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menjalankan Euclid diringkas oleh pakem cabang berikut: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menjalankan Euclid pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menjalankan Euclid dari awal sampai akhir: rumusan soal, penerapan pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular pada latihan menjalankan Euclid, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menjalankan Euclid yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menjalankan Euclid dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam koefisien Bezout tidak tunggal. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menjalankan Euclid kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal koefisien Bezout tidak tunggal untuk dipakai pada bab berikutnya, "FPB sebagai struktur". Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menjalankan Euclid sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: FPB sebagai struktur</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui himpunan kombinasi linier; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan FPB sebagai struktur sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Himpunan kombinasi linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan himpunan kombinasi linier secara tepat dalam rangkaian FPB sebagai struktur. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai himpunan kombinasi linier — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok himpunan kombinasi linier dalam FPB sebagai struktur</li>
    <li>Kerangka: akar primitif, indeks log diskret, dan periode desimal = ordo 10; dimensi hitung terkait: pseudoprima Carmichael 561 dan uji Fermat basis a</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: himpunan kombinasi linier dipahami mengikuti pakem cabang Teori Bilangan — kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Pembaca dikenalkan pada kosakata pokoknya — himpunan kombinasi linier — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di FPB sebagai struktur, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada himpunan kombinasi linier bertumpu pada pakem cabang ini: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal himpunan kombinasi linier dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi FPB sebagai struktur diambil kasus yang memuat himpunan kombinasi linier, lalu himpunan kombinasi linier dikerjakan mengikuti pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data himpunan kombinasi linier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga himpunan kombinasi linier harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam FPB sebagai struktur. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, himpunan kombinasi linier meletakkan bekal bagi seluruh rangkaian FPB sebagai struktur. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan FPB sebagai struktur dengan pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian FPB sebagai struktur. Pada akhir subbab, pembaca sanggup membedakan contoh kasus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam FPB sebagai struktur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam FPB sebagai struktur</li>
    <li>Kerangka: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); kerangka kerja terkait: pseudoprima Carmichael 561 dan uji Fermat basis a</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Teori Bilangan — akar primitif, indeks log diskret, dan periode desimal = ordo 10. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada FPB sebagai struktur umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi FPB sebagai struktur diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam FPB sebagai struktur. Ruang subbab sebelumnya ("Himpunan kombinasi linier") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Himpunan kombinasi linier" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan FPB sebagai struktur dengan pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian FPB sebagai struktur. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam FPB sebagai struktur</li>
    <li>Kerangka: resiprositas kuadratik lemma Gauss dan jacobi komposit; dimensi hitung terkait: pseudoprima Carmichael 561 dan uji Fermat basis a</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Teori Bilangan: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada FPB sebagai struktur umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam FPB sebagai struktur. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem resiprositas kuadratik lemma Gauss dan jacobi komposit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian FPB sebagai struktur. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam FPB sebagai struktur</li>
    <li>Kerangka: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; kerangka kerja terkait: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada FPB sebagai struktur umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi FPB sebagai struktur diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini FPB sebagai struktur dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menjalankan Euclid", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan FPB sebagai struktur dengan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan, kekeliruan khas pembaca adalah tertukar antara menyimpulkan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menjalankan Euclid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menjalankan Euclid secara tepat dalam rangkaian FPB sebagai struktur. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menjalankan Euclid — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menjalankan Euclid dalam FPB sebagai struktur</li>
    <li>Kerangka: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; dimensi hitung terkait: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menjalankan Euclid, dibaca persis dalam pakem cabang Teori Bilangan: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Pembaca dikenalkan pada kosakata pokoknya — latihan menjalankan Euclid — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di FPB sebagai struktur, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menjalankan Euclid.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menjalankan Euclid, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang FPB sebagai struktur yang memuat latihan menjalankan Euclid: diketahui dan ditanyakan ditulis lebih dulu, pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) diterapkan pada latihan menjalankan Euclid baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menjalankan Euclid diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menjalankan Euclid, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam FPB sebagai struktur. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kombinasi Bezout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, latihan menjalankan Euclid kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kombinasi Bezout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menjalankan Euclid ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kombinasi Bezout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kombinasi Bezout secara tepat dalam rangkaian FPB sebagai struktur. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kombinasi Bezout — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kombinasi Bezout dalam FPB sebagai struktur</li>
    <li>Kerangka: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; kerangka kerja terkait: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kombinasi Bezout sebagaimana dirumuskan pakem cabang Teori Bilangan: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kombinasi Bezout — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di FPB sebagai struktur, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kombinasi Bezout diringkas oleh pakem cabang berikut: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kombinasi Bezout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kombinasi Bezout dari awal sampai akhir: rumusan soal, penerapan pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur pada memeriksa kombinasi Bezout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kombinasi Bezout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kombinasi Bezout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam FPB sebagai struktur. Ruang subbab sebelumnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menjalankan Euclid" sebagai bekal masuk; tanpa bekal itu, memeriksa kombinasi Bezout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal FPB sebagai struktur untuk dipakai pada bab berikutnya, "Invers modular melalui Bezout". Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kombinasi Bezout sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa kombinasi Bezout rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam FPB sebagai struktur. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Invers modular melalui Bezout</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan invers modular melalui Bezout sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian invers modular melalui Bezout. Pada akhir subbab, pembaca sanggup membedakan contoh kasus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam invers modular melalui Bezout.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam invers modular melalui Bezout</li>
    <li>Kerangka: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; dimensi hitung terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam invers modular melalui Bezout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam invers modular melalui Bezout. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian invers modular melalui Bezout. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem resiprositas kuadratik lemma Gauss dan jacobi komposit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh kasus rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam invers modular melalui Bezout. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian invers modular melalui Bezout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam invers modular melalui Bezout</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; kerangka kerja terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di invers modular melalui Bezout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang invers modular melalui Bezout yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini invers modular melalui Bezout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian invers modular melalui Bezout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam invers modular melalui Bezout</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; dimensi hitung terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada invers modular melalui Bezout umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini invers modular melalui Bezout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem pseudoprima Carmichael 561 dan uji Fermat basis a; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian invers modular melalui Bezout. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam invers modular melalui Bezout</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; kerangka kerja terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Teori Bilangan — kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di invers modular melalui Bezout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi invers modular melalui Bezout diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam invers modular melalui Bezout. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kombinasi Bezout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kombinasi Bezout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan invers modular melalui Bezout dengan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat hasil, kekeliruan khas pembaca adalah tertukar antara mencatat hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kombinasi Bezout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kombinasi Bezout secara tepat dalam rangkaian invers modular melalui Bezout. Pada akhir subbab, pembaca sanggup membedakan memeriksa kombinasi Bezout dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam invers modular melalui Bezout.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kombinasi Bezout dalam invers modular melalui Bezout</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; dimensi hitung terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kombinasi Bezout, dibaca persis dalam pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Istilah penyusunnya — memeriksa kombinasi Bezout — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam invers modular melalui Bezout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: pseudoprima Carmichael 561 dan uji Fermat basis a. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kombinasi Bezout.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kombinasi Bezout, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang invers modular melalui Bezout yang memuat memeriksa kombinasi Bezout: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius diterapkan pada memeriksa kombinasi Bezout baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kombinasi Bezout diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kombinasi Bezout, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam invers modular melalui Bezout. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kombinasi Bezout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal invers modular melalui Bezout untuk dipakai pada bab berikutnya, "FPB lebih dari dua bilangan". Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa kombinasi Bezout ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pseudoprima Carmichael 561 dan uji Fermat basis a); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: FPB lebih dari dua bilangan</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan FPB lebih dari dua bilangan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian FPB lebih dari dua bilangan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kasus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam FPB lebih dari dua bilangan</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); dimensi hitung terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Teori Bilangan — fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada FPB lebih dari dua bilangan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi FPB lebih dari dua bilangan diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem resiprositas kuadratik lemma Gauss dan jacobi komposit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam FPB lebih dari dua bilangan. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian FPB lebih dari dua bilangan. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan FPB lebih dari dua bilangan dengan pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh kasus, kekeliruan khas pembaca adalah tertukar antara contoh kasus dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian FPB lebih dari dua bilangan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam FPB lebih dari dua bilangan</li>
    <li>Kerangka: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; kerangka kerja terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Teori Bilangan: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di FPB lebih dari dua bilangan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini FPB lebih dari dua bilangan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian FPB lebih dari dua bilangan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam FPB lebih dari dua bilangan</li>
    <li>Kerangka: akar primitif, indeks log diskret, dan periode desimal = ordo 10; dimensi hitung terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Teori Bilangan: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada FPB lebih dari dua bilangan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang FPB lebih dari dua bilangan yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini FPB lebih dari dua bilangan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian FPB lebih dari dua bilangan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam FPB lebih dari dua bilangan</li>
    <li>Kerangka: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); kerangka kerja terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Teori Bilangan: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada FPB lebih dari dua bilangan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang FPB lebih dari dua bilangan yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam FPB lebih dari dua bilangan. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menjalankan Euclid", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menjalankan Euclid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menjalankan Euclid secara tepat dalam rangkaian FPB lebih dari dua bilangan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menjalankan Euclid — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menjalankan Euclid dalam FPB lebih dari dua bilangan</li>
    <li>Kerangka: resiprositas kuadratik lemma Gauss dan jacobi komposit; dimensi hitung terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menjalankan Euclid dipahami mengikuti pakem cabang Teori Bilangan — fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Pembaca dikenalkan pada kosakata pokoknya — latihan menjalankan Euclid — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di FPB lebih dari dua bilangan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menjalankan Euclid bertumpu pada pakem cabang ini: pseudoprima Carmichael 561 dan uji Fermat basis a. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menjalankan Euclid dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi FPB lebih dari dua bilangan diambil kasus yang memuat latihan menjalankan Euclid, lalu latihan menjalankan Euclid dikerjakan mengikuti pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menjalankan Euclid dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menjalankan Euclid harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam FPB lebih dari dua bilangan. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menjalankan Euclid kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal FPB lebih dari dua bilangan untuk dipakai pada bab berikutnya, "Bilangan saling prima". Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan FPB lebih dari dua bilangan dengan pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menjalankan Euclid, kekeliruan khas pembaca adalah tertukar antara latihan menjalankan Euclid dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Bilangan saling prima</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bilangan saling prima sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian bilangan saling prima. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kasus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam bilangan saling prima</li>
    <li>Kerangka: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; dimensi hitung terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Teori Bilangan — faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bilangan saling prima. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bilangan saling prima diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bilangan saling prima. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian bilangan saling prima. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan bilangan saling prima dengan pakem pseudoprima Carmichael 561 dan uji Fermat basis a; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian bilangan saling prima. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam bilangan saling prima</li>
    <li>Kerangka: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; kerangka kerja terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Teori Bilangan — faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada bilangan saling prima umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bilangan saling prima diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bilangan saling prima. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan bilangan saling prima dengan pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian bilangan saling prima. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam bilangan saling prima</li>
    <li>Kerangka: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; dimensi hitung terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bilangan saling prima. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bilangan saling prima diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bilangan saling prima. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan bilangan saling prima dengan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian bilangan saling prima. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam bilangan saling prima</li>
    <li>Kerangka: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; kerangka kerja terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Teori Bilangan — fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada bilangan saling prima umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bilangan saling prima diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bilangan saling prima. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menjalankan Euclid", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan bilangan saling prima dengan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menjalankan Euclid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menjalankan Euclid secara tepat dalam rangkaian bilangan saling prima. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menjalankan Euclid — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menjalankan Euclid dalam bilangan saling prima</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; dimensi hitung terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menjalankan Euclid sebagaimana dirumuskan pakem cabang Teori Bilangan: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Pembaca dikenalkan pada kosakata pokoknya — latihan menjalankan Euclid — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bilangan saling prima, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menjalankan Euclid diringkas oleh pakem cabang berikut: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menjalankan Euclid pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menjalankan Euclid dari awal sampai akhir: rumusan soal, penerapan pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski pada latihan menjalankan Euclid, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menjalankan Euclid yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menjalankan Euclid dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bilangan saling prima. Ruang subbab sebelumnya ("Mencatat hasil") dan subbab berikutnya ("Memeriksa kombinasi Bezout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menjalankan Euclid kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kombinasi Bezout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menjalankan Euclid sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kombinasi Bezout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kombinasi Bezout secara tepat dalam rangkaian bilangan saling prima. Pada akhir subbab, pembaca sanggup membedakan memeriksa kombinasi Bezout dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bilangan saling prima.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kombinasi Bezout dalam bilangan saling prima</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; kerangka kerja terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kombinasi Bezout sebagaimana dirumuskan pakem cabang Teori Bilangan: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kombinasi Bezout — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bilangan saling prima, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kombinasi Bezout diringkas oleh pakem cabang berikut: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kombinasi Bezout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kombinasi Bezout dari awal sampai akhir: rumusan soal, penerapan pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 pada memeriksa kombinasi Bezout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kombinasi Bezout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kombinasi Bezout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bilangan saling prima dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menjalankan Euclid" sebagai bekal masuk; tanpa bekal itu, memeriksa kombinasi Bezout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bilangan saling prima untuk dipakai pada bab berikutnya, "Kesalahan umum Euclid Bezout". Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kombinasi Bezout sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum Euclid Bezout</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui salah menelusuri balik; Lupa tanda koefisien; Menyimpulkan FPB dari satu langkah; Cara memperbaiki. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kesalahan umum Euclid Bezout sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Salah menelusuri balik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan salah menelusuri balik secara tepat dalam rangkaian kesalahan umum Euclid Bezout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai salah menelusuri balik — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah menelusuri balik dalam kesalahan umum Euclid Bezout</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; dimensi hitung terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: salah menelusuri balik dipahami mengikuti pakem cabang Teori Bilangan — algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Istilah penyusunnya — salah menelusuri balik — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum Euclid Bezout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada salah menelusuri balik bertumpu pada pakem cabang ini: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal salah menelusuri balik dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum Euclid Bezout diambil kasus yang memuat salah menelusuri balik, lalu salah menelusuri balik dikerjakan mengikuti pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data salah menelusuri balik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga salah menelusuri balik harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum Euclid Bezout. Ruang subbab berikutnya ("Lupa tanda koefisien") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, salah menelusuri balik meletakkan bekal bagi seluruh rangkaian kesalahan umum Euclid Bezout. Ke depan, hasilnya diteruskan ke "Lupa tanda koefisien", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan kesalahan umum Euclid Bezout dengan pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Lupa tanda koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lupa tanda koefisien secara tepat dalam rangkaian kesalahan umum Euclid Bezout. Pada akhir subbab, pembaca sanggup membedakan lupa tanda koefisien dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan umum Euclid Bezout.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok lupa tanda koefisien dalam kesalahan umum Euclid Bezout</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; kerangka kerja terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lupa tanda koefisien, dibaca persis dalam pakem cabang Teori Bilangan: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Pembaca dikenalkan pada kosakata pokoknya — lupa tanda koefisien — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum Euclid Bezout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lupa tanda koefisien.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lupa tanda koefisien, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum Euclid Bezout yang memuat lupa tanda koefisien: diketahui dan ditanyakan ditulis lebih dulu, pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M diterapkan pada lupa tanda koefisien baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lupa tanda koefisien diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lupa tanda koefisien, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum Euclid Bezout. Ruang subbab sebelumnya ("Salah menelusuri balik") dan subbab berikutnya ("Menyimpulkan FPB dari satu langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah menelusuri balik" sebagai bekal masuk; tanpa bekal itu, lupa tanda koefisien kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan FPB dari satu langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem pseudoprima Carmichael 561 dan uji Fermat basis a dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan FPB dari satu langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan FPB dari satu langkah secara tepat dalam rangkaian kesalahan umum Euclid Bezout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan FPB dari satu langkah — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan FPB dari satu langkah dalam kesalahan umum Euclid Bezout</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); dimensi hitung terkait: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan FPB dari satu langkah sebagaimana dirumuskan pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Istilah penyusunnya — menyimpulkan FPB dari satu langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum Euclid Bezout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan FPB dari satu langkah diringkas oleh pakem cabang berikut: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan FPB dari satu langkah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan FPB dari satu langkah dari awal sampai akhir: rumusan soal, penerapan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) pada menyimpulkan FPB dari satu langkah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan FPB dari satu langkah yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan FPB dari satu langkah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum Euclid Bezout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Lupa tanda koefisien") dan subbab berikutnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Lupa tanda koefisien" sebagai bekal masuk; tanpa bekal itu, menyimpulkan FPB dari satu langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Cara memperbaiki", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem pseudoprima Carmichael 561 dan uji Fermat basis a; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan FPB dari satu langkah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyimpulkan FPB dari satu langkah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kesalahan umum Euclid Bezout. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara memperbaiki secara tepat dalam rangkaian kesalahan umum Euclid Bezout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cara memperbaiki — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok cara memperbaiki dalam kesalahan umum Euclid Bezout</li>
    <li>Kerangka: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; kerangka kerja terkait: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cara memperbaiki dipahami mengikuti pakem cabang Teori Bilangan — faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Istilah penyusunnya — cara memperbaiki — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum Euclid Bezout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cara memperbaiki bertumpu pada pakem cabang ini: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cara memperbaiki dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum Euclid Bezout diambil kasus yang memuat cara memperbaiki, lalu cara memperbaiki dikerjakan mengikuti pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cara memperbaiki dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cara memperbaiki harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum Euclid Bezout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan FPB dari satu langkah") dan subbab berikutnya ("Memeriksa kombinasi Bezout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan FPB dari satu langkah" sebagai bekal masuk; tanpa bekal itu, cara memperbaiki kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kombinasi Bezout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan kesalahan umum Euclid Bezout dengan pakem pseudoprima Carmichael 561 dan uji Fermat basis a; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada cara memperbaiki, kekeliruan khas pembaca adalah tertukar antara cara memperbaiki dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kombinasi Bezout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kombinasi Bezout secara tepat dalam rangkaian kesalahan umum Euclid Bezout. Pada akhir subbab, pembaca sanggup membedakan memeriksa kombinasi Bezout dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan umum Euclid Bezout.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kombinasi Bezout dalam kesalahan umum Euclid Bezout</li>
    <li>Kerangka: akar primitif, indeks log diskret, dan periode desimal = ordo 10; dimensi hitung terkait: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kombinasi Bezout sebagaimana dirumuskan pakem cabang Teori Bilangan: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange. Unsur istilah yang menyusunnya (memeriksa kombinasi Bezout) diurai lebih dulu, sebab kekeliruan pada kesalahan umum Euclid Bezout umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kombinasi Bezout diringkas oleh pakem cabang berikut: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kombinasi Bezout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kombinasi Bezout dari awal sampai akhir: rumusan soal, penerapan pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M pada memeriksa kombinasi Bezout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kombinasi Bezout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kombinasi Bezout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum Euclid Bezout. Ruang subbab sebelumnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Cara memperbaiki" sebagai bekal masuk; tanpa bekal itu, memeriksa kombinasi Bezout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kesalahan umum Euclid Bezout untuk dipakai pada bab berikutnya, "Latihan algoritma Euclid". Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kombinasi Bezout sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa kombinasi Bezout rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kesalahan umum Euclid Bezout. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan algoritma Euclid</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui soal dua bilangan; Soal tiga bilangan; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan algoritma Euclid sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal dua bilangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal dua bilangan secara tepat dalam rangkaian latihan algoritma Euclid. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal dua bilangan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal dua bilangan dalam latihan algoritma Euclid</li>
    <li>Kerangka: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); dimensi hitung terkait: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal dua bilangan, dibaca persis dalam pakem cabang Teori Bilangan: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Unsur istilah yang menyusunnya (soal dua bilangan) diurai lebih dulu, sebab kekeliruan pada latihan algoritma Euclid umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal dua bilangan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal dua bilangan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan algoritma Euclid yang memuat soal dua bilangan: diketahui dan ditanyakan ditulis lebih dulu, pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular diterapkan pada soal dua bilangan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal dua bilangan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal dua bilangan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan algoritma Euclid. Ruang subbab berikutnya ("Soal tiga bilangan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal dua bilangan meletakkan bekal bagi seluruh rangkaian latihan algoritma Euclid. Ke depan, hasilnya diteruskan ke "Soal tiga bilangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada soal dua bilangan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Soal tiga bilangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal tiga bilangan secara tepat dalam rangkaian latihan algoritma Euclid. Pada akhir subbab, pembaca sanggup membedakan soal tiga bilangan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan algoritma Euclid.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal tiga bilangan dalam latihan algoritma Euclid</li>
    <li>Kerangka: resiprositas kuadratik lemma Gauss dan jacobi komposit; kerangka kerja terkait: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti soal tiga bilangan sebagaimana dirumuskan pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Pembaca dikenalkan pada kosakata pokoknya — soal tiga bilangan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan algoritma Euclid, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur soal tiga bilangan diringkas oleh pakem cabang berikut: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi soal tiga bilangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus soal tiga bilangan dari awal sampai akhir: rumusan soal, penerapan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) pada soal tiga bilangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data soal tiga bilangan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang soal tiga bilangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan algoritma Euclid. Ruang subbab sebelumnya ("Soal dua bilangan") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal dua bilangan" sebagai bekal masuk; tanpa bekal itu, soal tiga bilangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil soal tiga bilangan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan algoritma Euclid. Pada akhir subbab, pembaca sanggup membedakan soal campuran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan algoritma Euclid.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan algoritma Euclid</li>
    <li>Kerangka: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; dimensi hitung terkait: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal campuran, dibaca persis dalam pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Istilah penyusunnya — soal campuran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan algoritma Euclid. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal campuran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal campuran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan algoritma Euclid yang memuat soal campuran: diketahui dan ditanyakan ditulis lebih dulu, pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell diterapkan pada soal campuran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal campuran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal campuran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan algoritma Euclid dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal tiga bilangan") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal tiga bilangan" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem resiprositas kuadratik lemma Gauss dan jacobi komposit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada soal campuran ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan algoritma Euclid. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pembahasan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan algoritma Euclid</li>
    <li>Kerangka: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; kerangka kerja terkait: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pembahasan, dibaca persis dalam pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (pembahasan) diurai lebih dulu, sebab kekeliruan pada latihan algoritma Euclid umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pembahasan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pembahasan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan algoritma Euclid yang memuat pembahasan: diketahui dan ditanyakan ditulis lebih dulu, pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur diterapkan pada pembahasan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pembahasan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pembahasan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan algoritma Euclid dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian latihan algoritma Euclid. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam latihan algoritma Euclid</li>
    <li>Kerangka: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; dimensi hitung terkait: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada latihan algoritma Euclid umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: pseudoprima Carmichael 561 dan uji Fermat basis a. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan algoritma Euclid yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan algoritma Euclid. Ruang subbab sebelumnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan algoritma Euclid untuk dipakai pada bab berikutnya, "Latihan Bezout". Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mencatat hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pseudoprima Carmichael 561 dan uji Fermat basis a); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Bezout</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui soal koefisien; Soal invers modular; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan Bezout sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal koefisien secara tepat dalam rangkaian latihan Bezout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal koefisien — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal koefisien dalam latihan Bezout</li>
    <li>Kerangka: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; dimensi hitung terkait: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal koefisien, dibaca persis dalam pakem cabang Teori Bilangan: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski. Pembaca dikenalkan pada kosakata pokoknya — soal koefisien — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Bezout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal koefisien.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal koefisien, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan Bezout yang memuat soal koefisien: diketahui dan ditanyakan ditulis lebih dulu, pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange diterapkan pada soal koefisien baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal koefisien diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal koefisien, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan Bezout. Ruang subbab berikutnya ("Soal invers modular") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal koefisien meletakkan bekal bagi seluruh rangkaian latihan Bezout. Ke depan, hasilnya diteruskan ke "Soal invers modular", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Soal invers modular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal invers modular secara tepat dalam rangkaian latihan Bezout. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok soal invers modular tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal invers modular dalam latihan Bezout</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; kerangka kerja terkait: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal invers modular dipahami mengikuti pakem cabang Teori Bilangan — kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Pembaca dikenalkan pada kosakata pokoknya — soal invers modular — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Bezout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal invers modular bertumpu pada pakem cabang ini: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal invers modular dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan Bezout diambil kasus yang memuat soal invers modular, lalu soal invers modular dikerjakan mengikuti pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal invers modular dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal invers modular harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan Bezout. Ruang subbab sebelumnya ("Soal koefisien") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal koefisien" sebagai bekal masuk; tanpa bekal itu, soal invers modular kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan latihan Bezout dengan pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada soal invers modular, kekeliruan khas pembaca adalah tertukar antara soal invers modular dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan Bezout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal campuran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan Bezout</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; dimensi hitung terkait: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal campuran dipahami mengikuti pakem cabang Teori Bilangan — faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Istilah penyusunnya — soal campuran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan Bezout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal campuran bertumpu pada pakem cabang ini: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal campuran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan Bezout diambil kasus yang memuat soal campuran, lalu soal campuran dikerjakan mengikuti pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal campuran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal campuran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan Bezout. Ruang subbab sebelumnya ("Soal invers modular") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal invers modular" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan latihan Bezout dengan pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada soal campuran, kekeliruan khas pembaca adalah tertukar antara soal campuran dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan Bezout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pembahasan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan Bezout</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; kerangka kerja terkait: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pembahasan sebagaimana dirumuskan pakem cabang Teori Bilangan: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Pembaca dikenalkan pada kosakata pokoknya — pembahasan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Bezout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pembahasan diringkas oleh pakem cabang berikut: pseudoprima Carmichael 561 dan uji Fermat basis a. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pembahasan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pembahasan dari awal sampai akhir: rumusan soal, penerapan pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 pada pembahasan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pembahasan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pembahasan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan Bezout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menjalankan Euclid", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pembahasan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pembahasan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan Bezout. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pseudoprima Carmichael 561 dan uji Fermat basis a, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menjalankan Euclid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menjalankan Euclid secara tepat dalam rangkaian latihan Bezout. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menjalankan Euclid dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menjalankan Euclid dalam latihan Bezout</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; dimensi hitung terkait: faktorisasi prima unik dan Euclid-Bezout substitusi mundur</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menjalankan Euclid sebagaimana dirumuskan pakem cabang Teori Bilangan: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Istilah penyusunnya — latihan menjalankan Euclid — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan Bezout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menjalankan Euclid diringkas oleh pakem cabang berikut: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menjalankan Euclid pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menjalankan Euclid dari awal sampai akhir: rumusan soal, penerapan pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski pada latihan menjalankan Euclid, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menjalankan Euclid yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menjalankan Euclid dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan Bezout. Ruang subbab sebelumnya ("Pembahasan") dan subbab berikutnya ("Memeriksa kombinasi Bezout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, latihan menjalankan Euclid kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kombinasi Bezout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menjalankan Euclid sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kombinasi Bezout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kombinasi Bezout secara tepat dalam rangkaian latihan Bezout. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kombinasi Bezout tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kombinasi Bezout dalam latihan Bezout</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); kerangka kerja terkait: faktorisasi prima unik dan Euclid-Bezout substitusi mundur</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kombinasi Bezout sebagaimana dirumuskan pakem cabang Teori Bilangan: resiprositas kuadratik lemma Gauss dan jacobi komposit. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kombinasi Bezout — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Bezout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kombinasi Bezout diringkas oleh pakem cabang berikut: pseudoprima Carmichael 561 dan uji Fermat basis a. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kombinasi Bezout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kombinasi Bezout dari awal sampai akhir: rumusan soal, penerapan pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M pada memeriksa kombinasi Bezout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kombinasi Bezout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kombinasi Bezout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan Bezout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menjalankan Euclid" sebagai bekal masuk; tanpa bekal itu, memeriksa kombinasi Bezout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan Bezout untuk dipakai pada bab berikutnya, "Soal cerita pembagian kelereng". Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kombinasi Bezout sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa kombinasi Bezout rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan Bezout. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pseudoprima Carmichael 561 dan uji Fermat basis a, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita pembagian kelereng</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui membaca data; Menghitung FPB; Menyimpulkan; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan soal cerita pembagian kelereng sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca data secara tepat dalam rangkaian soal cerita pembagian kelereng. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil membaca data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data dalam soal cerita pembagian kelereng</li>
    <li>Kerangka: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; dimensi hitung terkait: faktorisasi prima unik dan Euclid-Bezout substitusi mundur</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah membaca data, dibaca persis dalam pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Istilah penyusunnya — membaca data — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita pembagian kelereng. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks membaca data.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada membaca data, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita pembagian kelereng yang memuat membaca data: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius diterapkan pada membaca data baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada membaca data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada membaca data, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita pembagian kelereng. Ruang subbab berikutnya ("Menghitung FPB") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca data meletakkan bekal bagi seluruh rangkaian soal cerita pembagian kelereng. Ke depan, hasilnya diteruskan ke "Menghitung FPB", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung FPB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung FPB secara tepat dalam rangkaian soal cerita pembagian kelereng. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menghitung FPB — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghitung FPB dalam soal cerita pembagian kelereng</li>
    <li>Kerangka: akar primitif, indeks log diskret, dan periode desimal = ordo 10; kerangka kerja terkait: pseudoprima Carmichael 561 dan uji Fermat basis a</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menghitung FPB dipahami mengikuti pakem cabang Teori Bilangan — algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Istilah penyusunnya — menghitung FPB — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita pembagian kelereng. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menghitung FPB bertumpu pada pakem cabang ini: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menghitung FPB dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi soal cerita pembagian kelereng diambil kasus yang memuat menghitung FPB, lalu menghitung FPB dikerjakan mengikuti pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menghitung FPB dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menghitung FPB harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita pembagian kelereng. Ruang subbab sebelumnya ("Membaca data") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca data" sebagai bekal masuk; tanpa bekal itu, menghitung FPB kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan soal cerita pembagian kelereng dengan pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menghitung FPB, kekeliruan khas pembaca adalah tertukar antara menghitung FPB dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian soal cerita pembagian kelereng. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam soal cerita pembagian kelereng</li>
    <li>Kerangka: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); dimensi hitung terkait: pseudoprima Carmichael 561 dan uji Fermat basis a</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita pembagian kelereng, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita pembagian kelereng yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita pembagian kelereng. Ruang subbab sebelumnya ("Menghitung FPB") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menghitung FPB" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (akar primitif, indeks log diskret, dan periode desimal = ordo 10); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian soal cerita pembagian kelereng. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam soal cerita pembagian kelereng</li>
    <li>Kerangka: resiprositas kuadratik lemma Gauss dan jacobi komposit; kerangka kerja terkait: pseudoprima Carmichael 561 dan uji Fermat basis a</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa, dibaca persis dalam pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (memeriksa) diurai lebih dulu, sebab kekeliruan pada soal cerita pembagian kelereng umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita pembagian kelereng yang memuat memeriksa: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius diterapkan pada memeriksa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini soal cerita pembagian kelereng dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kombinasi Bezout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kombinasi Bezout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kombinasi Bezout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kombinasi Bezout secara tepat dalam rangkaian soal cerita pembagian kelereng. Pada akhir subbab, pembaca sanggup membedakan memeriksa kombinasi Bezout dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita pembagian kelereng.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kombinasi Bezout dalam soal cerita pembagian kelereng</li>
    <li>Kerangka: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; dimensi hitung terkait: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kombinasi Bezout dipahami mengikuti pakem cabang Teori Bilangan — algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (memeriksa kombinasi Bezout) diurai lebih dulu, sebab kekeliruan pada soal cerita pembagian kelereng umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kombinasi Bezout bertumpu pada pakem cabang ini: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kombinasi Bezout dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi soal cerita pembagian kelereng diambil kasus yang memuat memeriksa kombinasi Bezout, lalu memeriksa kombinasi Bezout dikerjakan mengikuti pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kombinasi Bezout dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kombinasi Bezout harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita pembagian kelereng. Ruang subbab sebelumnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, memeriksa kombinasi Bezout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal soal cerita pembagian kelereng untuk dipakai pada bab berikutnya, "Menaksir banyak langkah Euclid". Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan soal cerita pembagian kelereng dengan pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa kombinasi Bezout, kekeliruan khas pembaca adalah tertukar antara memeriksa kombinasi Bezout dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir banyak langkah Euclid</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh pembanding; Memeriksa kewajaran; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan menaksir banyak langkah Euclid sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pembanding secara tepat dalam rangkaian menaksir banyak langkah Euclid. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh pembanding dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pembanding dalam menaksir banyak langkah Euclid</li>
    <li>Kerangka: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; dimensi hitung terkait: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh pembanding dipahami mengikuti pakem cabang Teori Bilangan — teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Pembaca dikenalkan pada kosakata pokoknya — contoh pembanding — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir banyak langkah Euclid, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh pembanding bertumpu pada pakem cabang ini: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh pembanding dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir banyak langkah Euclid diambil kasus yang memuat contoh pembanding, lalu contoh pembanding dikerjakan mengikuti pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh pembanding dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh pembanding harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir banyak langkah Euclid. Ruang subbab berikutnya ("Memeriksa kewajaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh pembanding meletakkan bekal bagi seluruh rangkaian menaksir banyak langkah Euclid. Ke depan, hasilnya diteruskan ke "Memeriksa kewajaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan menaksir banyak langkah Euclid dengan pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh pembanding, kekeliruan khas pembaca adalah tertukar antara contoh pembanding dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kewajaran secara tepat dalam rangkaian menaksir banyak langkah Euclid. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kewajaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kewajaran dalam menaksir banyak langkah Euclid</li>
    <li>Kerangka: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; kerangka kerja terkait: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kewajaran, dibaca persis dalam pakem cabang Teori Bilangan: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kewajaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir banyak langkah Euclid, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kewajaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kewajaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir banyak langkah Euclid yang memuat memeriksa kewajaran: diketahui dan ditanyakan ditulis lebih dulu, pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 diterapkan pada memeriksa kewajaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kewajaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kewajaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir banyak langkah Euclid dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh pembanding") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pembanding" sebagai bekal masuk; tanpa bekal itu, memeriksa kewajaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem resiprositas kuadratik lemma Gauss dan jacobi komposit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian menaksir banyak langkah Euclid. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam menaksir banyak langkah Euclid</li>
    <li>Kerangka: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; dimensi hitung terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir banyak langkah Euclid, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem resiprositas kuadratik lemma Gauss dan jacobi komposit pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir banyak langkah Euclid. Ruang subbab sebelumnya ("Memeriksa kewajaran") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa kewajaran" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem pseudoprima Carmichael 561 dan uji Fermat basis a; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyimpulkan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam menaksir banyak langkah Euclid. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian menaksir banyak langkah Euclid. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam menaksir banyak langkah Euclid</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; kerangka kerja terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Teori Bilangan — resiprositas kuadratik lemma Gauss dan jacobi komposit. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menaksir banyak langkah Euclid. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir banyak langkah Euclid diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir banyak langkah Euclid. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menjalankan Euclid", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan menaksir banyak langkah Euclid dengan pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat hasil, kekeliruan khas pembaca adalah tertukar antara mencatat hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menjalankan Euclid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menjalankan Euclid secara tepat dalam rangkaian menaksir banyak langkah Euclid. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menjalankan Euclid tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menjalankan Euclid dalam menaksir banyak langkah Euclid</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; dimensi hitung terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menjalankan Euclid, dibaca persis dalam pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Pembaca dikenalkan pada kosakata pokoknya — latihan menjalankan Euclid — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir banyak langkah Euclid, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menjalankan Euclid.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menjalankan Euclid, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir banyak langkah Euclid yang memuat latihan menjalankan Euclid: diketahui dan ditanyakan ditulis lebih dulu, pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 diterapkan pada latihan menjalankan Euclid baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menjalankan Euclid diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menjalankan Euclid, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir banyak langkah Euclid. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menjalankan Euclid kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal menaksir banyak langkah Euclid untuk dipakai pada bab berikutnya, "Tabel langkah Euclid". Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menjalankan Euclid ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Tabel langkah Euclid</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui kolom pembagian; Kolom sisa; Contoh pengisian; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tabel langkah Euclid sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kolom pembagian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom pembagian secara tepat dalam rangkaian tabel langkah Euclid. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kolom pembagian tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom pembagian dalam tabel langkah Euclid</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; dimensi hitung terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kolom pembagian, dibaca persis dalam pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (kolom pembagian) diurai lebih dulu, sebab kekeliruan pada tabel langkah Euclid umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kolom pembagian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kolom pembagian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel langkah Euclid yang memuat kolom pembagian: diketahui dan ditanyakan ditulis lebih dulu, pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) diterapkan pada kolom pembagian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kolom pembagian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kolom pembagian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tabel langkah Euclid. Ruang subbab berikutnya ("Kolom sisa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kolom pembagian meletakkan bekal bagi seluruh rangkaian tabel langkah Euclid. Ke depan, hasilnya diteruskan ke "Kolom sisa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Kolom sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom sisa secara tepat dalam rangkaian tabel langkah Euclid. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kolom sisa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom sisa dalam tabel langkah Euclid</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; kerangka kerja terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kolom sisa sebagaimana dirumuskan pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Pembaca dikenalkan pada kosakata pokoknya — kolom sisa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel langkah Euclid, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kolom sisa diringkas oleh pakem cabang berikut: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kolom sisa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kolom sisa dari awal sampai akhir: rumusan soal, penerapan pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) pada kolom sisa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kolom sisa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kolom sisa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel langkah Euclid dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Kolom pembagian") dan subbab berikutnya ("Contoh pengisian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom pembagian" sebagai bekal masuk; tanpa bekal itu, kolom sisa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh pengisian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kolom sisa sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pengisian secara tepat dalam rangkaian tabel langkah Euclid. Pada akhir subbab, pembaca sanggup membedakan contoh pengisian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel langkah Euclid.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pengisian dalam tabel langkah Euclid</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); dimensi hitung terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh pengisian, dibaca persis dalam pakem cabang Teori Bilangan: resiprositas kuadratik lemma Gauss dan jacobi komposit. Istilah penyusunnya — contoh pengisian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tabel langkah Euclid. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh pengisian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh pengisian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel langkah Euclid yang memuat contoh pengisian: diketahui dan ditanyakan ditulis lebih dulu, pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular diterapkan pada contoh pengisian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh pengisian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh pengisian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel langkah Euclid. Ruang subbab sebelumnya ("Kolom sisa") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom sisa" sebagai bekal masuk; tanpa bekal itu, contoh pengisian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh pengisian ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian tabel langkah Euclid. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel langkah Euclid.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam tabel langkah Euclid</li>
    <li>Kerangka: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; kerangka kerja terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Teori Bilangan: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel langkah Euclid, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: resiprositas kuadratik lemma Gauss dan jacobi komposit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem pseudoprima Carmichael 561 dan uji Fermat basis a pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tabel langkah Euclid. Ruang subbab sebelumnya ("Contoh pengisian") dan subbab berikutnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pengisian" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menjalankan Euclid", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menjalankan Euclid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menjalankan Euclid secara tepat dalam rangkaian tabel langkah Euclid. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menjalankan Euclid tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menjalankan Euclid dalam tabel langkah Euclid</li>
    <li>Kerangka: akar primitif, indeks log diskret, dan periode desimal = ordo 10; dimensi hitung terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menjalankan Euclid dipahami mengikuti pakem cabang Teori Bilangan — akar primitif, indeks log diskret, dan periode desimal = ordo 10. Istilah penyusunnya — latihan menjalankan Euclid — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tabel langkah Euclid. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menjalankan Euclid bertumpu pada pakem cabang ini: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menjalankan Euclid dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tabel langkah Euclid diambil kasus yang memuat latihan menjalankan Euclid, lalu latihan menjalankan Euclid dikerjakan mengikuti pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menjalankan Euclid dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menjalankan Euclid harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tabel langkah Euclid. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Memeriksa kombinasi Bezout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, latihan menjalankan Euclid kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kombinasi Bezout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan tabel langkah Euclid dengan pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menjalankan Euclid, kekeliruan khas pembaca adalah tertukar antara latihan menjalankan Euclid dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kombinasi Bezout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kombinasi Bezout secara tepat dalam rangkaian tabel langkah Euclid. Pada akhir subbab, pembaca sanggup membedakan memeriksa kombinasi Bezout dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel langkah Euclid.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kombinasi Bezout dalam tabel langkah Euclid</li>
    <li>Kerangka: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); kerangka kerja terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kombinasi Bezout, dibaca persis dalam pakem cabang Teori Bilangan: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Istilah penyusunnya — memeriksa kombinasi Bezout — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tabel langkah Euclid. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kombinasi Bezout.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kombinasi Bezout, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel langkah Euclid yang memuat memeriksa kombinasi Bezout: diketahui dan ditanyakan ditulis lebih dulu, pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell diterapkan pada memeriksa kombinasi Bezout baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kombinasi Bezout diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kombinasi Bezout, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel langkah Euclid dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menjalankan Euclid") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menjalankan Euclid" sebagai bekal masuk; tanpa bekal itu, memeriksa kombinasi Bezout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal tabel langkah Euclid untuk dipakai pada bab berikutnya, "Bezout dan persamaan linier". Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Bezout dan persamaan linier</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh pembanding; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bezout dan persamaan linier sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pembanding secara tepat dalam rangkaian bezout dan persamaan linier. Pada akhir subbab, pembaca sanggup membedakan contoh pembanding dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bezout dan persamaan linier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pembanding dalam bezout dan persamaan linier</li>
    <li>Kerangka: resiprositas kuadratik lemma Gauss dan jacobi komposit; dimensi hitung terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh pembanding sebagaimana dirumuskan pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Istilah penyusunnya — contoh pembanding — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bezout dan persamaan linier. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh pembanding diringkas oleh pakem cabang berikut: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh pembanding pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh pembanding dari awal sampai akhir: rumusan soal, penerapan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) pada contoh pembanding, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh pembanding yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh pembanding dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bezout dan persamaan linier dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh pembanding meletakkan bekal bagi seluruh rangkaian bezout dan persamaan linier. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh pembanding sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian bezout dan persamaan linier. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam bezout dan persamaan linier</li>
    <li>Kerangka: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; kerangka kerja terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bezout dan persamaan linier. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: pseudoprima Carmichael 561 dan uji Fermat basis a. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bezout dan persamaan linier yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem resiprositas kuadratik lemma Gauss dan jacobi komposit diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bezout dan persamaan linier dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh pembanding") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pembanding" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pseudoprima Carmichael 561 dan uji Fermat basis a); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian bezout dan persamaan linier. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bezout dan persamaan linier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam bezout dan persamaan linier</li>
    <li>Kerangka: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; dimensi hitung terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada bezout dan persamaan linier umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bezout dan persamaan linier diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bezout dan persamaan linier. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan bezout dan persamaan linier dengan pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan, kekeliruan khas pembaca adalah tertukar antara menyimpulkan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian bezout dan persamaan linier. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam bezout dan persamaan linier</li>
    <li>Kerangka: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; kerangka kerja terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bezout dan persamaan linier. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem pseudoprima Carmichael 561 dan uji Fermat basis a pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bezout dan persamaan linier dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kombinasi Bezout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kombinasi Bezout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kombinasi Bezout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kombinasi Bezout secara tepat dalam rangkaian bezout dan persamaan linier. Pada akhir subbab, pembaca sanggup membedakan memeriksa kombinasi Bezout dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bezout dan persamaan linier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kombinasi Bezout dalam bezout dan persamaan linier</li>
    <li>Kerangka: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; dimensi hitung terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kombinasi Bezout, dibaca persis dalam pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Istilah penyusunnya — memeriksa kombinasi Bezout — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bezout dan persamaan linier. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: pseudoprima Carmichael 561 dan uji Fermat basis a. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kombinasi Bezout.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kombinasi Bezout, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bezout dan persamaan linier yang memuat memeriksa kombinasi Bezout: diketahui dan ditanyakan ditulis lebih dulu, pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) diterapkan pada memeriksa kombinasi Bezout baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kombinasi Bezout diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kombinasi Bezout, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bezout dan persamaan linier. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kombinasi Bezout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bezout dan persamaan linier untuk dipakai pada bab berikutnya, "Kajian kasus invers modular dua bilangan". Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa kombinasi Bezout ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pseudoprima Carmichael 561 dan uji Fermat basis a); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus invers modular dua bilangan</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Algoritma Euclid dan Identitas Bezout" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui membaca data; Menghitung; Menyimpulkan; Menyusun laporan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kajian kasus invers modular dua bilangan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca data secara tepat dalam rangkaian kajian kasus invers modular dua bilangan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai membaca data — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data dalam kajian kasus invers modular dua bilangan</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; dimensi hitung terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: membaca data dipahami mengikuti pakem cabang Teori Bilangan — kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Pembaca dikenalkan pada kosakata pokoknya — membaca data — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus invers modular dua bilangan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada membaca data bertumpu pada pakem cabang ini: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal membaca data dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus invers modular dua bilangan diambil kasus yang memuat membaca data, lalu membaca data dikerjakan mengikuti pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data membaca data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga membaca data harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus invers modular dua bilangan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Menghitung") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca data meletakkan bekal bagi seluruh rangkaian kajian kasus invers modular dua bilangan. Ke depan, hasilnya diteruskan ke "Menghitung", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan kajian kasus invers modular dua bilangan dengan pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung secara tepat dalam rangkaian kajian kasus invers modular dua bilangan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menghitung dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghitung dalam kajian kasus invers modular dua bilangan</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; kerangka kerja terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menghitung dipahami mengikuti pakem cabang Teori Bilangan — kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Pembaca dikenalkan pada kosakata pokoknya — menghitung — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus invers modular dua bilangan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menghitung bertumpu pada pakem cabang ini: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menghitung dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus invers modular dua bilangan diambil kasus yang memuat menghitung, lalu menghitung dikerjakan mengikuti pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menghitung dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menghitung harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus invers modular dua bilangan. Ruang subbab sebelumnya ("Membaca data") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca data" sebagai bekal masuk; tanpa bekal itu, menghitung kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan kajian kasus invers modular dua bilangan dengan pakem resiprositas kuadratik lemma Gauss dan jacobi komposit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menghitung, kekeliruan khas pembaca adalah tertukar antara menghitung dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian kajian kasus invers modular dua bilangan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam kajian kasus invers modular dua bilangan</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; dimensi hitung terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus invers modular dua bilangan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus invers modular dua bilangan diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus invers modular dua bilangan. Ruang subbab sebelumnya ("Menghitung") dan subbab berikutnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menghitung" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyusun laporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan kajian kasus invers modular dua bilangan dengan pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun laporan secara tepat dalam rangkaian kajian kasus invers modular dua bilangan. Pada akhir subbab, pembaca sanggup membedakan menyusun laporan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kajian kasus invers modular dua bilangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun laporan dalam kajian kasus invers modular dua bilangan</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; kerangka kerja terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyusun laporan, dibaca persis dalam pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Istilah penyusunnya — menyusun laporan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus invers modular dua bilangan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyusun laporan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyusun laporan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus invers modular dua bilangan yang memuat menyusun laporan: diketahui dan ditanyakan ditulis lebih dulu, pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange diterapkan pada menyusun laporan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyusun laporan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyusun laporan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus invers modular dua bilangan. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, menyusun laporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyusun laporan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian kajian kasus invers modular dua bilangan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam kajian kasus invers modular dua bilangan</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); dimensi hitung terkait: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Teori Bilangan — kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada kajian kasus invers modular dua bilangan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus invers modular dua bilangan diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus invers modular dua bilangan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun laporan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan kajian kasus invers modular dua bilangan dengan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
