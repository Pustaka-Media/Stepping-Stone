<h1>Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Batas Cakupan:</strong> pseudoprime Fermat, bilangan Carmichael, serta uji Fermat-Euler beserta sifatnya; pseudoprime kuadratik beserta kriteria Euler-Jacobi menjadi milik rumpun 04, uji primasitas komputasional lanjutannya menjadi milik cabang Ilmu Komputer, keamanan faktorisasi RSA menjadi milik cabang Aljabar Buku 35.</p>

<details>
<summary><h2>Bab 1: Gagasan uji keprimaan berbasis Fermat</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui teorema kecil sebagai saringan; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gagasan uji keprimaan berbasis Fermat sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Teorema kecil sebagai saringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teorema kecil sebagai saringan secara tepat dalam rangkaian gagasan uji keprimaan berbasis Fermat. Pada akhir subbab, pembaca sanggup membedakan teorema kecil sebagai saringan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan uji keprimaan berbasis Fermat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teorema kecil sebagai saringan dalam gagasan uji keprimaan berbasis Fermat</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; dimensi hitung terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teorema kecil sebagai saringan sebagaimana dirumuskan pakem cabang Teori Bilangan: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Pembaca dikenalkan pada kosakata pokoknya — teorema kecil sebagai saringan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gagasan uji keprimaan berbasis Fermat, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teorema kecil sebagai saringan diringkas oleh pakem cabang berikut: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teorema kecil sebagai saringan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teorema kecil sebagai saringan dari awal sampai akhir: rumusan soal, penerapan pakem pseudoprima Carmichael 561 dan uji Fermat basis a pada teorema kecil sebagai saringan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teorema kecil sebagai saringan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teorema kecil sebagai saringan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan uji keprimaan berbasis Fermat dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, teorema kecil sebagai saringan meletakkan bekal bagi seluruh rangkaian gagasan uji keprimaan berbasis Fermat. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teorema kecil sebagai saringan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian gagasan uji keprimaan berbasis Fermat. Pada akhir subbab, pembaca sanggup membedakan contoh kasus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan uji keprimaan berbasis Fermat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam gagasan uji keprimaan berbasis Fermat</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; kerangka kerja terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Teori Bilangan — pseudoprima Carmichael 561 dan uji Fermat basis a. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada gagasan uji keprimaan berbasis Fermat umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan uji keprimaan berbasis Fermat diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan uji keprimaan berbasis Fermat. Ruang subbab sebelumnya ("Teorema kecil sebagai saringan") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teorema kecil sebagai saringan" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan gagasan uji keprimaan berbasis Fermat dengan pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh kasus, kekeliruan khas pembaca adalah tertukar antara contoh kasus dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian gagasan uji keprimaan berbasis Fermat. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam gagasan uji keprimaan berbasis Fermat</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; dimensi hitung terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Teori Bilangan — Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan uji keprimaan berbasis Fermat. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: pseudoprima Carmichael 561 dan uji Fermat basis a. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan uji keprimaan berbasis Fermat diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan uji keprimaan berbasis Fermat. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan gagasan uji keprimaan berbasis Fermat dengan pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa hasil, kekeliruan khas pembaca adalah tertukar antara memeriksa hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian gagasan uji keprimaan berbasis Fermat. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan uji keprimaan berbasis Fermat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam gagasan uji keprimaan berbasis Fermat</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; kerangka kerja terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Teori Bilangan: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada gagasan uji keprimaan berbasis Fermat umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: pseudoprima Carmichael 561 dan uji Fermat basis a. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan uji keprimaan berbasis Fermat yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan uji keprimaan berbasis Fermat. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menguji dengan Fermat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menguji dengan Fermat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pseudoprima Carmichael 561 dan uji Fermat basis a); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji dengan Fermat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menguji dengan Fermat secara tepat dalam rangkaian gagasan uji keprimaan berbasis Fermat. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menguji dengan Fermat tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menguji dengan Fermat dalam gagasan uji keprimaan berbasis Fermat</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); dimensi hitung terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menguji dengan Fermat dipahami mengikuti pakem cabang Teori Bilangan — pseudoprima Carmichael 561 dan uji Fermat basis a. Unsur istilah yang menyusunnya (latihan menguji dengan Fermat) diurai lebih dulu, sebab kekeliruan pada gagasan uji keprimaan berbasis Fermat umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menguji dengan Fermat bertumpu pada pakem cabang ini: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menguji dengan Fermat dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan uji keprimaan berbasis Fermat diambil kasus yang memuat latihan menguji dengan Fermat, lalu latihan menguji dengan Fermat dikerjakan mengikuti pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menguji dengan Fermat dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menguji dengan Fermat harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan uji keprimaan berbasis Fermat. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kesalahan uji") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, latihan menguji dengan Fermat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kesalahan uji", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan gagasan uji keprimaan berbasis Fermat dengan pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menguji dengan Fermat, kekeliruan khas pembaca adalah tertukar antara latihan menguji dengan Fermat dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kesalahan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kesalahan uji secara tepat dalam rangkaian gagasan uji keprimaan berbasis Fermat. Pada akhir subbab, pembaca sanggup membedakan memeriksa kesalahan uji dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan uji keprimaan berbasis Fermat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kesalahan uji dalam gagasan uji keprimaan berbasis Fermat</li>
    <li>Kerangka: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; kerangka kerja terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kesalahan uji, dibaca persis dalam pakem cabang Teori Bilangan: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Istilah penyusunnya — memeriksa kesalahan uji — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan uji keprimaan berbasis Fermat. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: pseudoprima Carmichael 561 dan uji Fermat basis a. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kesalahan uji.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kesalahan uji, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan uji keprimaan berbasis Fermat yang memuat memeriksa kesalahan uji: diketahui dan ditanyakan ditulis lebih dulu, pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell diterapkan pada memeriksa kesalahan uji baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kesalahan uji diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kesalahan uji, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan uji keprimaan berbasis Fermat. Ruang subbab sebelumnya ("Latihan menguji dengan Fermat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menguji dengan Fermat" sebagai bekal masuk; tanpa bekal itu, memeriksa kesalahan uji kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gagasan uji keprimaan berbasis Fermat untuk dipakai pada bab berikutnya, "Basis uji dan sisa". Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa kesalahan uji ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pseudoprima Carmichael 561 dan uji Fermat basis a); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Basis uji dan sisa</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan basis uji dan sisa sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian basis uji dan sisa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kasus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam basis uji dan sisa</li>
    <li>Kerangka: akar primitif, indeks log diskret, dan periode desimal = ordo 10; dimensi hitung terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam basis uji dan sisa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem pseudoprima Carmichael 561 dan uji Fermat basis a pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam basis uji dan sisa. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian basis uji dan sisa. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian basis uji dan sisa. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam basis uji dan sisa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam basis uji dan sisa</li>
    <li>Kerangka: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); kerangka kerja terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada basis uji dan sisa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam basis uji dan sisa. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem resiprositas kuadratik lemma Gauss dan jacobi komposit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian basis uji dan sisa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam basis uji dan sisa</li>
    <li>Kerangka: resiprositas kuadratik lemma Gauss dan jacobi komposit; dimensi hitung terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam basis uji dan sisa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang basis uji dan sisa yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem pseudoprima Carmichael 561 dan uji Fermat basis a diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam basis uji dan sisa. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem resiprositas kuadratik lemma Gauss dan jacobi komposit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian basis uji dan sisa. Pada akhir subbab, pembaca sanggup membedakan mencatat hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam basis uji dan sisa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam basis uji dan sisa</li>
    <li>Kerangka: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; kerangka kerja terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada basis uji dan sisa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: pseudoprima Carmichael 561 dan uji Fermat basis a. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang basis uji dan sisa yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam basis uji dan sisa. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kesalahan uji") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kesalahan uji", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mencatat hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pseudoprima Carmichael 561 dan uji Fermat basis a); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kesalahan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kesalahan uji secara tepat dalam rangkaian basis uji dan sisa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kesalahan uji — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kesalahan uji dalam basis uji dan sisa</li>
    <li>Kerangka: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; dimensi hitung terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kesalahan uji dipahami mengikuti pakem cabang Teori Bilangan — teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Istilah penyusunnya — memeriksa kesalahan uji — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam basis uji dan sisa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kesalahan uji bertumpu pada pakem cabang ini: pseudoprima Carmichael 561 dan uji Fermat basis a. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kesalahan uji dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi basis uji dan sisa diambil kasus yang memuat memeriksa kesalahan uji, lalu memeriksa kesalahan uji dikerjakan mengikuti pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kesalahan uji dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kesalahan uji harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam basis uji dan sisa. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kesalahan uji kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal basis uji dan sisa untuk dipakai pada bab berikutnya, "Pseudoprime basis dua". Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan basis uji dan sisa dengan pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa kesalahan uji, kekeliruan khas pembaca adalah tertukar antara memeriksa kesalahan uji dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pseudoprime basis dua</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pseudoprime basis dua sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian pseudoprime basis dua. Pada akhir subbab, pembaca sanggup membedakan contoh kasus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pseudoprime basis dua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam pseudoprime basis dua</li>
    <li>Kerangka: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; dimensi hitung terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pseudoprime basis dua. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem resiprositas kuadratik lemma Gauss dan jacobi komposit pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pseudoprime basis dua dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian pseudoprime basis dua. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian pseudoprime basis dua. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam pseudoprime basis dua</li>
    <li>Kerangka: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; kerangka kerja terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Teori Bilangan — pseudoprima Carmichael 561 dan uji Fermat basis a. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada pseudoprime basis dua umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pseudoprime basis dua diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pseudoprime basis dua dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan pseudoprime basis dua dengan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian pseudoprime basis dua. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam pseudoprime basis dua</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; dimensi hitung terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pseudoprime basis dua, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pseudoprime basis dua yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pseudoprime basis dua. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (akar primitif, indeks log diskret, dan periode desimal = ordo 10); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian pseudoprime basis dua. Pada akhir subbab, pembaca sanggup membedakan mencatat hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pseudoprime basis dua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam pseudoprime basis dua</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; kerangka kerja terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pseudoprime basis dua. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pseudoprime basis dua dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menguji dengan Fermat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menguji dengan Fermat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji dengan Fermat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menguji dengan Fermat secara tepat dalam rangkaian pseudoprime basis dua. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menguji dengan Fermat — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menguji dengan Fermat dalam pseudoprime basis dua</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; dimensi hitung terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menguji dengan Fermat dipahami mengikuti pakem cabang Teori Bilangan — pseudoprima Carmichael 561 dan uji Fermat basis a. Istilah penyusunnya — latihan menguji dengan Fermat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pseudoprime basis dua. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menguji dengan Fermat bertumpu pada pakem cabang ini: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menguji dengan Fermat dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pseudoprime basis dua diambil kasus yang memuat latihan menguji dengan Fermat, lalu latihan menguji dengan Fermat dikerjakan mengikuti pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menguji dengan Fermat dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menguji dengan Fermat harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pseudoprime basis dua. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menguji dengan Fermat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pseudoprime basis dua untuk dipakai pada bab berikutnya, "Pseudoprime basis lain". Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan pseudoprime basis dua dengan pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menguji dengan Fermat, kekeliruan khas pembaca adalah tertukar antara latihan menguji dengan Fermat dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pseudoprime basis lain</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pseudoprime basis lain sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian pseudoprime basis lain. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kasus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam pseudoprime basis lain</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; dimensi hitung terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada pseudoprime basis lain umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pseudoprime basis lain. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian pseudoprime basis lain. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh kasus rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pseudoprime basis lain. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian pseudoprime basis lain. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pseudoprime basis lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam pseudoprime basis lain</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); kerangka kerja terkait: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pseudoprime basis lain, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: resiprositas kuadratik lemma Gauss dan jacobi komposit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pseudoprime basis lain yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pseudoprime basis lain. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian pseudoprime basis lain. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam pseudoprime basis lain</li>
    <li>Kerangka: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; dimensi hitung terkait: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — pseudoprima Carmichael 561 dan uji Fermat basis a. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada pseudoprime basis lain umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pseudoprime basis lain diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem resiprositas kuadratik lemma Gauss dan jacobi komposit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pseudoprime basis lain. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan pseudoprime basis lain dengan pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian pseudoprime basis lain. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam pseudoprime basis lain</li>
    <li>Kerangka: akar primitif, indeks log diskret, dan periode desimal = ordo 10; kerangka kerja terkait: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pseudoprime basis lain, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pseudoprime basis lain. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menguji dengan Fermat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menguji dengan Fermat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pseudoprime basis lain. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji dengan Fermat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menguji dengan Fermat secara tepat dalam rangkaian pseudoprime basis lain. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menguji dengan Fermat — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menguji dengan Fermat dalam pseudoprime basis lain</li>
    <li>Kerangka: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); dimensi hitung terkait: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menguji dengan Fermat, dibaca persis dalam pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — latihan menguji dengan Fermat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pseudoprime basis lain, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menguji dengan Fermat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menguji dengan Fermat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pseudoprime basis lain yang memuat latihan menguji dengan Fermat: diketahui dan ditanyakan ditulis lebih dulu, pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) diterapkan pada latihan menguji dengan Fermat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menguji dengan Fermat diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menguji dengan Fermat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pseudoprime basis lain dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") dan subbab berikutnya ("Memeriksa kesalahan uji") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menguji dengan Fermat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kesalahan uji", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menguji dengan Fermat ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kesalahan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kesalahan uji secara tepat dalam rangkaian pseudoprime basis lain. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kesalahan uji dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kesalahan uji dalam pseudoprime basis lain</li>
    <li>Kerangka: resiprositas kuadratik lemma Gauss dan jacobi komposit; kerangka kerja terkait: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kesalahan uji, dibaca persis dalam pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kesalahan uji — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pseudoprime basis lain, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kesalahan uji.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kesalahan uji, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pseudoprime basis lain yang memuat memeriksa kesalahan uji: diketahui dan ditanyakan ditulis lebih dulu, pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell diterapkan pada memeriksa kesalahan uji baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kesalahan uji diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kesalahan uji, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pseudoprime basis lain dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menguji dengan Fermat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menguji dengan Fermat" sebagai bekal masuk; tanpa bekal itu, memeriksa kesalahan uji kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pseudoprime basis lain untuk dipakai pada bab berikutnya, "Bilangan Carmichael". Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bilangan Carmichael</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh terkecil; Contoh berikutnya; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bilangan Carmichael sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh terkecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh terkecil secara tepat dalam rangkaian bilangan Carmichael. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh terkecil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh terkecil dalam bilangan Carmichael</li>
    <li>Kerangka: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; dimensi hitung terkait: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh terkecil sebagaimana dirumuskan pakem cabang Teori Bilangan: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Istilah penyusunnya — contoh terkecil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bilangan Carmichael. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh terkecil diringkas oleh pakem cabang berikut: pseudoprima Carmichael 561 dan uji Fermat basis a. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh terkecil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh terkecil dari awal sampai akhir: rumusan soal, penerapan pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) pada contoh terkecil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh terkecil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh terkecil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bilangan Carmichael. Ruang subbab berikutnya ("Contoh berikutnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh terkecil meletakkan bekal bagi seluruh rangkaian bilangan Carmichael. Ke depan, hasilnya diteruskan ke "Contoh berikutnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh terkecil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh terkecil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bilangan Carmichael. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pseudoprima Carmichael 561 dan uji Fermat basis a, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Contoh berikutnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh berikutnya secara tepat dalam rangkaian bilangan Carmichael. Pada akhir subbab, pembaca sanggup membedakan contoh berikutnya dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bilangan Carmichael.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh berikutnya dalam bilangan Carmichael</li>
    <li>Kerangka: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; kerangka kerja terkait: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh berikutnya, dibaca persis dalam pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Unsur istilah yang menyusunnya (contoh berikutnya) diurai lebih dulu, sebab kekeliruan pada bilangan Carmichael umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh berikutnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh berikutnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bilangan Carmichael yang memuat contoh berikutnya: diketahui dan ditanyakan ditulis lebih dulu, pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur diterapkan pada contoh berikutnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh berikutnya diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh berikutnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bilangan Carmichael. Ruang subbab sebelumnya ("Contoh terkecil") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh terkecil" sebagai bekal masuk; tanpa bekal itu, contoh berikutnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian bilangan Carmichael. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam bilangan Carmichael</li>
    <li>Kerangka: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; dimensi hitung terkait: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Teori Bilangan — pseudoprima Carmichael 561 dan uji Fermat basis a. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bilangan Carmichael. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bilangan Carmichael diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bilangan Carmichael. Ruang subbab sebelumnya ("Contoh berikutnya") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh berikutnya" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan bilangan Carmichael dengan pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian bilangan Carmichael. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam bilangan Carmichael</li>
    <li>Kerangka: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; kerangka kerja terkait: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bilangan Carmichael, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bilangan Carmichael diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bilangan Carmichael dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Memeriksa kesalahan uji") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kesalahan uji", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan bilangan Carmichael dengan pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kesalahan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kesalahan uji secara tepat dalam rangkaian bilangan Carmichael. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kesalahan uji dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kesalahan uji dalam bilangan Carmichael</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; dimensi hitung terkait: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kesalahan uji, dibaca persis dalam pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kesalahan uji — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bilangan Carmichael, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kesalahan uji.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kesalahan uji, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bilangan Carmichael yang memuat memeriksa kesalahan uji: diketahui dan ditanyakan ditulis lebih dulu, pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) diterapkan pada memeriksa kesalahan uji baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kesalahan uji diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kesalahan uji, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bilangan Carmichael dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, memeriksa kesalahan uji kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bilangan Carmichael untuk dipakai pada bab berikutnya, "Ciri bilangan Carmichael". Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Ciri bilangan Carmichael</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan ciri bilangan Carmichael sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian ciri bilangan Carmichael. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kasus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam ciri bilangan Carmichael</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; dimensi hitung terkait: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ciri bilangan Carmichael. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam ciri bilangan Carmichael. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian ciri bilangan Carmichael. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian ciri bilangan Carmichael. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam ciri bilangan Carmichael</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; kerangka kerja terkait: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Teori Bilangan — pseudoprima Carmichael 561 dan uji Fermat basis a. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada ciri bilangan Carmichael umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ciri bilangan Carmichael diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini ciri bilangan Carmichael dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan ciri bilangan Carmichael dengan pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian ciri bilangan Carmichael. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam ciri bilangan Carmichael</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; dimensi hitung terkait: faktorisasi prima unik dan Euclid-Bezout substitusi mundur</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di ciri bilangan Carmichael, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ciri bilangan Carmichael diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam ciri bilangan Carmichael. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan ciri bilangan Carmichael dengan pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian ciri bilangan Carmichael. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam ciri bilangan Carmichael</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); kerangka kerja terkait: faktorisasi prima unik dan Euclid-Bezout substitusi mundur</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Teori Bilangan: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ciri bilangan Carmichael. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: pseudoprima Carmichael 561 dan uji Fermat basis a. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam ciri bilangan Carmichael. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menguji dengan Fermat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menguji dengan Fermat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam ciri bilangan Carmichael. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pseudoprima Carmichael 561 dan uji Fermat basis a, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji dengan Fermat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menguji dengan Fermat secara tepat dalam rangkaian ciri bilangan Carmichael. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menguji dengan Fermat tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menguji dengan Fermat dalam ciri bilangan Carmichael</li>
    <li>Kerangka: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; dimensi hitung terkait: faktorisasi prima unik dan Euclid-Bezout substitusi mundur</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menguji dengan Fermat dipahami mengikuti pakem cabang Teori Bilangan — pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — latihan menguji dengan Fermat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di ciri bilangan Carmichael, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menguji dengan Fermat bertumpu pada pakem cabang ini: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menguji dengan Fermat dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ciri bilangan Carmichael diambil kasus yang memuat latihan menguji dengan Fermat, lalu latihan menguji dengan Fermat dikerjakan mengikuti pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menguji dengan Fermat dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menguji dengan Fermat harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini ciri bilangan Carmichael dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menguji dengan Fermat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal ciri bilangan Carmichael untuk dipakai pada bab berikutnya, "Uji Euler dan kriteria terkait". Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan ciri bilangan Carmichael dengan pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menguji dengan Fermat, kekeliruan khas pembaca adalah tertukar antara latihan menguji dengan Fermat dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Uji Euler dan kriteria terkait</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan uji Euler dan kriteria terkait sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian uji Euler dan kriteria terkait. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kasus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam uji Euler dan kriteria terkait</li>
    <li>Kerangka: akar primitif, indeks log diskret, dan periode desimal = ordo 10; dimensi hitung terkait: pseudoprima Carmichael 561 dan uji Fermat basis a</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Teori Bilangan: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam uji Euler dan kriteria terkait. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang uji Euler dan kriteria terkait yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam uji Euler dan kriteria terkait. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian uji Euler dan kriteria terkait. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem pseudoprima Carmichael 561 dan uji Fermat basis a dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh kasus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian uji Euler dan kriteria terkait. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam uji Euler dan kriteria terkait.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam uji Euler dan kriteria terkait</li>
    <li>Kerangka: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); kerangka kerja terkait: pseudoprima Carmichael 561 dan uji Fermat basis a</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Teori Bilangan — residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam uji Euler dan kriteria terkait. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi uji Euler dan kriteria terkait diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini uji Euler dan kriteria terkait dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan uji Euler dan kriteria terkait dengan pakem resiprositas kuadratik lemma Gauss dan jacobi komposit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa hasil, kekeliruan khas pembaca adalah tertukar antara memeriksa hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian uji Euler dan kriteria terkait. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam uji Euler dan kriteria terkait</li>
    <li>Kerangka: resiprositas kuadratik lemma Gauss dan jacobi komposit; dimensi hitung terkait: pseudoprima Carmichael 561 dan uji Fermat basis a</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di uji Euler dan kriteria terkait, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi uji Euler dan kriteria terkait diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam uji Euler dan kriteria terkait. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan uji Euler dan kriteria terkait dengan pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan, kekeliruan khas pembaca adalah tertukar antara menyimpulkan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian uji Euler dan kriteria terkait. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam uji Euler dan kriteria terkait</li>
    <li>Kerangka: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; kerangka kerja terkait: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Teori Bilangan: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada uji Euler dan kriteria terkait umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini uji Euler dan kriteria terkait dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menguji dengan Fermat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menguji dengan Fermat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem resiprositas kuadratik lemma Gauss dan jacobi komposit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam uji Euler dan kriteria terkait. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji dengan Fermat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menguji dengan Fermat secara tepat dalam rangkaian uji Euler dan kriteria terkait. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menguji dengan Fermat — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menguji dengan Fermat dalam uji Euler dan kriteria terkait</li>
    <li>Kerangka: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; dimensi hitung terkait: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menguji dengan Fermat sebagaimana dirumuskan pakem cabang Teori Bilangan: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Pembaca dikenalkan pada kosakata pokoknya — latihan menguji dengan Fermat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di uji Euler dan kriteria terkait, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menguji dengan Fermat diringkas oleh pakem cabang berikut: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menguji dengan Fermat pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menguji dengan Fermat dari awal sampai akhir: rumusan soal, penerapan pakem pseudoprima Carmichael 561 dan uji Fermat basis a pada latihan menguji dengan Fermat, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menguji dengan Fermat yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menguji dengan Fermat dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam uji Euler dan kriteria terkait. Ruang subbab sebelumnya ("Mencatat hasil") dan subbab berikutnya ("Memeriksa kesalahan uji") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menguji dengan Fermat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kesalahan uji", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menguji dengan Fermat sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menguji dengan Fermat rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam uji Euler dan kriteria terkait. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kesalahan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kesalahan uji secara tepat dalam rangkaian uji Euler dan kriteria terkait. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kesalahan uji dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kesalahan uji dalam uji Euler dan kriteria terkait</li>
    <li>Kerangka: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; kerangka kerja terkait: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kesalahan uji, dibaca persis dalam pakem cabang Teori Bilangan: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Istilah penyusunnya — memeriksa kesalahan uji — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam uji Euler dan kriteria terkait. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kesalahan uji.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kesalahan uji, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang uji Euler dan kriteria terkait yang memuat memeriksa kesalahan uji: diketahui dan ditanyakan ditulis lebih dulu, pakem pseudoprima Carmichael 561 dan uji Fermat basis a diterapkan pada memeriksa kesalahan uji baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kesalahan uji diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kesalahan uji, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam uji Euler dan kriteria terkait. Ruang subbab sebelumnya ("Latihan menguji dengan Fermat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menguji dengan Fermat" sebagai bekal masuk; tanpa bekal itu, memeriksa kesalahan uji kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal uji Euler dan kriteria terkait untuk dipakai pada bab berikutnya, "Uji prima kuat". Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa kesalahan uji ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Uji prima kuat</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan uji prima kuat sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian uji prima kuat. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kasus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam uji prima kuat</li>
    <li>Kerangka: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; dimensi hitung terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Teori Bilangan: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam uji prima kuat. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini uji prima kuat dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian uji prima kuat. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh kasus rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam uji prima kuat. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian uji prima kuat. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam uji prima kuat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam uji prima kuat</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; kerangka kerja terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Teori Bilangan — faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada uji prima kuat umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: resiprositas kuadratik lemma Gauss dan jacobi komposit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi uji prima kuat diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam uji prima kuat. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan uji prima kuat dengan pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian uji prima kuat. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam uji prima kuat</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; dimensi hitung terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Teori Bilangan: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di uji prima kuat, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam uji prima kuat. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyimpulkan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam uji prima kuat. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian uji prima kuat. Pada akhir subbab, pembaca sanggup membedakan mencatat hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam uji prima kuat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam uji prima kuat</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; kerangka kerja terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Teori Bilangan: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada uji prima kuat umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang uji prima kuat yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam uji prima kuat. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kesalahan uji") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kesalahan uji", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kesalahan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kesalahan uji secara tepat dalam rangkaian uji prima kuat. Pada akhir subbab, pembaca sanggup membedakan memeriksa kesalahan uji dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam uji prima kuat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kesalahan uji dalam uji prima kuat</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; dimensi hitung terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kesalahan uji dipahami mengikuti pakem cabang Teori Bilangan — faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Unsur istilah yang menyusunnya (memeriksa kesalahan uji) diurai lebih dulu, sebab kekeliruan pada uji prima kuat umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kesalahan uji bertumpu pada pakem cabang ini: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kesalahan uji dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi uji prima kuat diambil kasus yang memuat memeriksa kesalahan uji, lalu memeriksa kesalahan uji dikerjakan mengikuti pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kesalahan uji dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kesalahan uji harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini uji prima kuat dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kesalahan uji kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal uji prima kuat untuk dipakai pada bab berikutnya, "Peluang salah simpul pada uji berulang". Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan uji prima kuat dengan pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa kesalahan uji, kekeliruan khas pembaca adalah tertukar antara memeriksa kesalahan uji dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Peluang salah simpul pada uji berulang</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peluang salah simpul pada uji berulang sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian peluang salah simpul pada uji berulang. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kasus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam peluang salah simpul pada uji berulang</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); dimensi hitung terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Teori Bilangan: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peluang salah simpul pada uji berulang, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peluang salah simpul pada uji berulang yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peluang salah simpul pada uji berulang. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian peluang salah simpul pada uji berulang. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh kasus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (akar primitif, indeks log diskret, dan periode desimal = ordo 10); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian peluang salah simpul pada uji berulang. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam peluang salah simpul pada uji berulang</li>
    <li>Kerangka: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; kerangka kerja terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Teori Bilangan — resiprositas kuadratik lemma Gauss dan jacobi komposit. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peluang salah simpul pada uji berulang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peluang salah simpul pada uji berulang diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peluang salah simpul pada uji berulang. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan peluang salah simpul pada uji berulang dengan pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian peluang salah simpul pada uji berulang. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam peluang salah simpul pada uji berulang</li>
    <li>Kerangka: akar primitif, indeks log diskret, dan periode desimal = ordo 10; dimensi hitung terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Teori Bilangan: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peluang salah simpul pada uji berulang, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peluang salah simpul pada uji berulang yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem pseudoprima Carmichael 561 dan uji Fermat basis a diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peluang salah simpul pada uji berulang dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem resiprositas kuadratik lemma Gauss dan jacobi komposit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (akar primitif, indeks log diskret, dan periode desimal = ordo 10); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian peluang salah simpul pada uji berulang. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam peluang salah simpul pada uji berulang</li>
    <li>Kerangka: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); kerangka kerja terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peluang salah simpul pada uji berulang, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peluang salah simpul pada uji berulang yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peluang salah simpul pada uji berulang. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menguji dengan Fermat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menguji dengan Fermat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem resiprositas kuadratik lemma Gauss dan jacobi komposit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mencatat hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (akar primitif, indeks log diskret, dan periode desimal = ordo 10); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji dengan Fermat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menguji dengan Fermat secara tepat dalam rangkaian peluang salah simpul pada uji berulang. Pada akhir subbab, pembaca sanggup membedakan latihan menguji dengan Fermat dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam peluang salah simpul pada uji berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menguji dengan Fermat dalam peluang salah simpul pada uji berulang</li>
    <li>Kerangka: resiprositas kuadratik lemma Gauss dan jacobi komposit; dimensi hitung terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menguji dengan Fermat, dibaca persis dalam pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — latihan menguji dengan Fermat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peluang salah simpul pada uji berulang, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menguji dengan Fermat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menguji dengan Fermat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peluang salah simpul pada uji berulang yang memuat latihan menguji dengan Fermat: diketahui dan ditanyakan ditulis lebih dulu, pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur diterapkan pada latihan menguji dengan Fermat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menguji dengan Fermat diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menguji dengan Fermat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peluang salah simpul pada uji berulang. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menguji dengan Fermat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peluang salah simpul pada uji berulang untuk dipakai pada bab berikutnya, "Membandingkan beberapa uji". Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menguji dengan Fermat ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Membandingkan beberapa uji</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh pembanding; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan membandingkan beberapa uji sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pembanding secara tepat dalam rangkaian membandingkan beberapa uji. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh pembanding — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pembanding dalam membandingkan beberapa uji</li>
    <li>Kerangka: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; dimensi hitung terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh pembanding sebagaimana dirumuskan pakem cabang Teori Bilangan: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Pembaca dikenalkan pada kosakata pokoknya — contoh pembanding — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di membandingkan beberapa uji, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh pembanding diringkas oleh pakem cabang berikut: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh pembanding pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh pembanding dari awal sampai akhir: rumusan soal, penerapan pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur pada contoh pembanding, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh pembanding yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh pembanding dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam membandingkan beberapa uji. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh pembanding meletakkan bekal bagi seluruh rangkaian membandingkan beberapa uji. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh pembanding sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian membandingkan beberapa uji. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam membandingkan beberapa uji</li>
    <li>Kerangka: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; kerangka kerja terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Teori Bilangan — pseudoprima Carmichael 561 dan uji Fermat basis a. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada membandingkan beberapa uji umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi membandingkan beberapa uji diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam membandingkan beberapa uji. Ruang subbab sebelumnya ("Contoh pembanding") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pembanding" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan membandingkan beberapa uji dengan pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian membandingkan beberapa uji. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam membandingkan beberapa uji</li>
    <li>Kerangka: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; dimensi hitung terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — akar primitif, indeks log diskret, dan periode desimal = ordo 10. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di membandingkan beberapa uji, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi membandingkan beberapa uji diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam membandingkan beberapa uji. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan membandingkan beberapa uji dengan pakem resiprositas kuadratik lemma Gauss dan jacobi komposit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan, kekeliruan khas pembaca adalah tertukar antara menyimpulkan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian membandingkan beberapa uji. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam membandingkan beberapa uji</li>
    <li>Kerangka: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; kerangka kerja terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Teori Bilangan: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di membandingkan beberapa uji, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang membandingkan beberapa uji yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini membandingkan beberapa uji dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menguji dengan Fermat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menguji dengan Fermat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji dengan Fermat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menguji dengan Fermat secara tepat dalam rangkaian membandingkan beberapa uji. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menguji dengan Fermat — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menguji dengan Fermat dalam membandingkan beberapa uji</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; dimensi hitung terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menguji dengan Fermat sebagaimana dirumuskan pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — latihan menguji dengan Fermat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di membandingkan beberapa uji, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menguji dengan Fermat diringkas oleh pakem cabang berikut: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menguji dengan Fermat pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menguji dengan Fermat dari awal sampai akhir: rumusan soal, penerapan pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange pada latihan menguji dengan Fermat, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menguji dengan Fermat yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menguji dengan Fermat dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam membandingkan beberapa uji. Ruang subbab sebelumnya ("Mencatat hasil") dan subbab berikutnya ("Memeriksa kesalahan uji") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menguji dengan Fermat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kesalahan uji", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menguji dengan Fermat sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menguji dengan Fermat rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam membandingkan beberapa uji. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kesalahan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kesalahan uji secara tepat dalam rangkaian membandingkan beberapa uji. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kesalahan uji tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kesalahan uji dalam membandingkan beberapa uji</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; kerangka kerja terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kesalahan uji dipahami mengikuti pakem cabang Teori Bilangan — resiprositas kuadratik lemma Gauss dan jacobi komposit. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kesalahan uji — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di membandingkan beberapa uji, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kesalahan uji bertumpu pada pakem cabang ini: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kesalahan uji dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi membandingkan beberapa uji diambil kasus yang memuat memeriksa kesalahan uji, lalu memeriksa kesalahan uji dikerjakan mengikuti pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kesalahan uji dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kesalahan uji harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam membandingkan beberapa uji. Ruang subbab sebelumnya ("Latihan menguji dengan Fermat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menguji dengan Fermat" sebagai bekal masuk; tanpa bekal itu, memeriksa kesalahan uji kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal membandingkan beberapa uji untuk dipakai pada bab berikutnya, "Tabel uji dan kelemahan". Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan membandingkan beberapa uji dengan pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel uji dan kelemahan</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui kolom uji; Kolom kelemahan; Contoh pengisian; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tabel uji dan kelemahan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kolom uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom uji secara tepat dalam rangkaian tabel uji dan kelemahan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kolom uji tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom uji dalam tabel uji dan kelemahan</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; dimensi hitung terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kolom uji, dibaca persis dalam pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (kolom uji) diurai lebih dulu, sebab kekeliruan pada tabel uji dan kelemahan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kolom uji.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kolom uji, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel uji dan kelemahan yang memuat kolom uji: diketahui dan ditanyakan ditulis lebih dulu, pakem pseudoprima Carmichael 561 dan uji Fermat basis a diterapkan pada kolom uji baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kolom uji diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kolom uji, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel uji dan kelemahan. Ruang subbab berikutnya ("Kolom kelemahan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kolom uji meletakkan bekal bagi seluruh rangkaian tabel uji dan kelemahan. Ke depan, hasilnya diteruskan ke "Kolom kelemahan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Kolom kelemahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom kelemahan secara tepat dalam rangkaian tabel uji dan kelemahan. Pada akhir subbab, pembaca sanggup membedakan kolom kelemahan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel uji dan kelemahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom kelemahan dalam tabel uji dan kelemahan</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; kerangka kerja terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kolom kelemahan sebagaimana dirumuskan pakem cabang Teori Bilangan: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Unsur istilah yang menyusunnya (kolom kelemahan) diurai lebih dulu, sebab kekeliruan pada tabel uji dan kelemahan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kolom kelemahan diringkas oleh pakem cabang berikut: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kolom kelemahan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kolom kelemahan dari awal sampai akhir: rumusan soal, penerapan pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular pada kolom kelemahan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kolom kelemahan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kolom kelemahan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel uji dan kelemahan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Kolom uji") dan subbab berikutnya ("Contoh pengisian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom uji" sebagai bekal masuk; tanpa bekal itu, kolom kelemahan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh pengisian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem resiprositas kuadratik lemma Gauss dan jacobi komposit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kolom kelemahan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pengisian secara tepat dalam rangkaian tabel uji dan kelemahan. Pada akhir subbab, pembaca sanggup membedakan contoh pengisian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel uji dan kelemahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pengisian dalam tabel uji dan kelemahan</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); dimensi hitung terkait: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh pengisian sebagaimana dirumuskan pakem cabang Teori Bilangan: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Pembaca dikenalkan pada kosakata pokoknya — contoh pengisian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel uji dan kelemahan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh pengisian diringkas oleh pakem cabang berikut: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh pengisian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh pengisian dari awal sampai akhir: rumusan soal, penerapan pakem pseudoprima Carmichael 561 dan uji Fermat basis a pada contoh pengisian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh pengisian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh pengisian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tabel uji dan kelemahan. Ruang subbab sebelumnya ("Kolom kelemahan") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom kelemahan" sebagai bekal masuk; tanpa bekal itu, contoh pengisian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem resiprositas kuadratik lemma Gauss dan jacobi komposit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh pengisian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh pengisian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam tabel uji dan kelemahan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian tabel uji dan kelemahan. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel uji dan kelemahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam tabel uji dan kelemahan</li>
    <li>Kerangka: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; kerangka kerja terkait: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Teori Bilangan: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tabel uji dan kelemahan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel uji dan kelemahan yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem resiprositas kuadratik lemma Gauss dan jacobi komposit diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel uji dan kelemahan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh pengisian") dan subbab berikutnya ("Memeriksa kesalahan uji") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pengisian" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kesalahan uji", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kesalahan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kesalahan uji secara tepat dalam rangkaian tabel uji dan kelemahan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kesalahan uji dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kesalahan uji dalam tabel uji dan kelemahan</li>
    <li>Kerangka: akar primitif, indeks log diskret, dan periode desimal = ordo 10; dimensi hitung terkait: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kesalahan uji sebagaimana dirumuskan pakem cabang Teori Bilangan: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kesalahan uji — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel uji dan kelemahan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kesalahan uji diringkas oleh pakem cabang berikut: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kesalahan uji pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kesalahan uji dari awal sampai akhir: rumusan soal, penerapan pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell pada memeriksa kesalahan uji, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kesalahan uji yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kesalahan uji dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tabel uji dan kelemahan. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kesalahan uji kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal tabel uji dan kelemahan untuk dipakai pada bab berikutnya, "Kesalahan umum uji prima". Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kesalahan uji sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa kesalahan uji rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam tabel uji dan kelemahan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum uji prima</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui menganggap lolos satu basis berarti prima; Salah menghitung pangkat modular; Lupa memeriksa kesalingan prima basis; Cara memperbaiki. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kesalahan umum uji prima sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Menganggap lolos satu basis berarti prima</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menganggap lolos satu basis berarti prima secara tepat dalam rangkaian kesalahan umum uji prima. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menganggap lolos satu basis berarti prima tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menganggap lolos satu basis berarti prima dalam kesalahan umum uji prima</li>
    <li>Kerangka: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); dimensi hitung terkait: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menganggap lolos satu basis berarti prima, dibaca persis dalam pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — menganggap lolos satu basis berarti prima — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum uji prima, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menganggap lolos satu basis berarti prima.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menganggap lolos satu basis berarti prima, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum uji prima yang memuat menganggap lolos satu basis berarti prima: diketahui dan ditanyakan ditulis lebih dulu, pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange diterapkan pada menganggap lolos satu basis berarti prima baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menganggap lolos satu basis berarti prima diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menganggap lolos satu basis berarti prima, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum uji prima dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah menghitung pangkat modular") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, menganggap lolos satu basis berarti prima meletakkan bekal bagi seluruh rangkaian kesalahan umum uji prima. Ke depan, hasilnya diteruskan ke "Salah menghitung pangkat modular", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah menghitung pangkat modular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan salah menghitung pangkat modular secara tepat dalam rangkaian kesalahan umum uji prima. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok salah menghitung pangkat modular tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah menghitung pangkat modular dalam kesalahan umum uji prima</li>
    <li>Kerangka: resiprositas kuadratik lemma Gauss dan jacobi komposit; kerangka kerja terkait: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti salah menghitung pangkat modular sebagaimana dirumuskan pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Unsur istilah yang menyusunnya (salah menghitung pangkat modular) diurai lebih dulu, sebab kekeliruan pada kesalahan umum uji prima umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur salah menghitung pangkat modular diringkas oleh pakem cabang berikut: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi salah menghitung pangkat modular pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus salah menghitung pangkat modular dari awal sampai akhir: rumusan soal, penerapan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) pada salah menghitung pangkat modular, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data salah menghitung pangkat modular yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang salah menghitung pangkat modular dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum uji prima dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menganggap lolos satu basis berarti prima") dan subbab berikutnya ("Lupa memeriksa kesalingan prima basis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menganggap lolos satu basis berarti prima" sebagai bekal masuk; tanpa bekal itu, salah menghitung pangkat modular kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Lupa memeriksa kesalingan prima basis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil salah menghitung pangkat modular sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada salah menghitung pangkat modular rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kesalahan umum uji prima. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Lupa memeriksa kesalingan prima basis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lupa memeriksa kesalingan prima basis secara tepat dalam rangkaian kesalahan umum uji prima. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lupa memeriksa kesalingan prima basis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok lupa memeriksa kesalingan prima basis dalam kesalahan umum uji prima</li>
    <li>Kerangka: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; dimensi hitung terkait: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: lupa memeriksa kesalingan prima basis dipahami mengikuti pakem cabang Teori Bilangan — pseudoprima Carmichael 561 dan uji Fermat basis a. Istilah penyusunnya — lupa memeriksa kesalingan prima basis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum uji prima. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada lupa memeriksa kesalingan prima basis bertumpu pada pakem cabang ini: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal lupa memeriksa kesalingan prima basis dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum uji prima diambil kasus yang memuat lupa memeriksa kesalingan prima basis, lalu lupa memeriksa kesalingan prima basis dikerjakan mengikuti pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data lupa memeriksa kesalingan prima basis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga lupa memeriksa kesalingan prima basis harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum uji prima. Ruang subbab sebelumnya ("Salah menghitung pangkat modular") dan subbab berikutnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah menghitung pangkat modular" sebagai bekal masuk; tanpa bekal itu, lupa memeriksa kesalingan prima basis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Cara memperbaiki", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan kesalahan umum uji prima dengan pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara memperbaiki secara tepat dalam rangkaian kesalahan umum uji prima. Pada akhir subbab, pembaca sanggup membedakan cara memperbaiki dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan umum uji prima.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok cara memperbaiki dalam kesalahan umum uji prima</li>
    <li>Kerangka: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; kerangka kerja terkait: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cara memperbaiki, dibaca persis dalam pakem cabang Teori Bilangan: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Pembaca dikenalkan pada kosakata pokoknya — cara memperbaiki — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum uji prima, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cara memperbaiki.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cara memperbaiki, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum uji prima yang memuat cara memperbaiki: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius diterapkan pada cara memperbaiki baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cara memperbaiki diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cara memperbaiki, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum uji prima. Ruang subbab sebelumnya ("Lupa memeriksa kesalingan prima basis") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Lupa memeriksa kesalingan prima basis" sebagai bekal masuk; tanpa bekal itu, cara memperbaiki kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem resiprositas kuadratik lemma Gauss dan jacobi komposit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada cara memperbaiki ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian kesalahan umum uji prima. Pada akhir subbab, pembaca sanggup membedakan mencatat hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan umum uji prima.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam kesalahan umum uji prima</li>
    <li>Kerangka: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; dimensi hitung terkait: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Teori Bilangan: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum uji prima. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: resiprositas kuadratik lemma Gauss dan jacobi komposit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum uji prima yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum uji prima. Ruang subbab sebelumnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Cara memperbaiki" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kesalahan umum uji prima untuk dipakai pada bab berikutnya, "Latihan pseudoprime". Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan pseudoprime</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui soal basis dua; Soal basis tiga; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan pseudoprime sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal basis dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal basis dua secara tepat dalam rangkaian latihan pseudoprime. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal basis dua dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal basis dua dalam latihan pseudoprime</li>
    <li>Kerangka: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; dimensi hitung terkait: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal basis dua, dibaca persis dalam pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Unsur istilah yang menyusunnya (soal basis dua) diurai lebih dulu, sebab kekeliruan pada latihan pseudoprime umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal basis dua.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal basis dua, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan pseudoprime yang memuat soal basis dua: diketahui dan ditanyakan ditulis lebih dulu, pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular diterapkan pada soal basis dua baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal basis dua diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal basis dua, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan pseudoprime dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Soal basis tiga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal basis dua meletakkan bekal bagi seluruh rangkaian latihan pseudoprime. Ke depan, hasilnya diteruskan ke "Soal basis tiga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada soal basis dua ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Soal basis tiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal basis tiga secara tepat dalam rangkaian latihan pseudoprime. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal basis tiga — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal basis tiga dalam latihan pseudoprime</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; kerangka kerja terkait: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal basis tiga, dibaca persis dalam pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — soal basis tiga — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan pseudoprime, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: resiprositas kuadratik lemma Gauss dan jacobi komposit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal basis tiga.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal basis tiga, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan pseudoprime yang memuat soal basis tiga: diketahui dan ditanyakan ditulis lebih dulu, pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell diterapkan pada soal basis tiga baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal basis tiga diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal basis tiga, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan pseudoprime. Ruang subbab sebelumnya ("Soal basis dua") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal basis dua" sebagai bekal masuk; tanpa bekal itu, soal basis tiga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan pseudoprime. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok soal campuran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan pseudoprime</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; dimensi hitung terkait: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal campuran, dibaca persis dalam pakem cabang Teori Bilangan: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski. Unsur istilah yang menyusunnya (soal campuran) diurai lebih dulu, sebab kekeliruan pada latihan pseudoprime umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal campuran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal campuran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan pseudoprime yang memuat soal campuran: diketahui dan ditanyakan ditulis lebih dulu, pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M diterapkan pada soal campuran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal campuran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal campuran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan pseudoprime. Ruang subbab sebelumnya ("Soal basis tiga") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal basis tiga" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada soal campuran ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan pseudoprime. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pembahasan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan pseudoprime</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; kerangka kerja terkait: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pembahasan dipahami mengikuti pakem cabang Teori Bilangan — fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Istilah penyusunnya — pembahasan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan pseudoprime. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pembahasan bertumpu pada pakem cabang ini: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pembahasan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan pseudoprime diambil kasus yang memuat pembahasan, lalu pembahasan dikerjakan mengikuti pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pembahasan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pembahasan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan pseudoprime. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Latihan menguji dengan Fermat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menguji dengan Fermat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan latihan pseudoprime dengan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji dengan Fermat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menguji dengan Fermat secara tepat dalam rangkaian latihan pseudoprime. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menguji dengan Fermat tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menguji dengan Fermat dalam latihan pseudoprime</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; dimensi hitung terkait: faktorisasi prima unik dan Euclid-Bezout substitusi mundur</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menguji dengan Fermat, dibaca persis dalam pakem cabang Teori Bilangan: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Istilah penyusunnya — latihan menguji dengan Fermat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan pseudoprime. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: pseudoprima Carmichael 561 dan uji Fermat basis a. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menguji dengan Fermat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menguji dengan Fermat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan pseudoprime yang memuat latihan menguji dengan Fermat: diketahui dan ditanyakan ditulis lebih dulu, pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell diterapkan pada latihan menguji dengan Fermat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menguji dengan Fermat diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menguji dengan Fermat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan pseudoprime. Ruang subbab sebelumnya ("Pembahasan") dan subbab berikutnya ("Memeriksa kesalahan uji") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, latihan menguji dengan Fermat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kesalahan uji", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menguji dengan Fermat ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pseudoprima Carmichael 561 dan uji Fermat basis a); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kesalahan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kesalahan uji secara tepat dalam rangkaian latihan pseudoprime. Pada akhir subbab, pembaca sanggup membedakan memeriksa kesalahan uji dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan pseudoprime.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kesalahan uji dalam latihan pseudoprime</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); kerangka kerja terkait: faktorisasi prima unik dan Euclid-Bezout substitusi mundur</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kesalahan uji sebagaimana dirumuskan pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Istilah penyusunnya — memeriksa kesalahan uji — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan pseudoprime. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kesalahan uji diringkas oleh pakem cabang berikut: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kesalahan uji pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kesalahan uji dari awal sampai akhir: rumusan soal, penerapan pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular pada memeriksa kesalahan uji, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kesalahan uji yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kesalahan uji dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan pseudoprime dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menguji dengan Fermat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menguji dengan Fermat" sebagai bekal masuk; tanpa bekal itu, memeriksa kesalahan uji kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan pseudoprime untuk dipakai pada bab berikutnya, "Latihan Carmichael". Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kesalahan uji sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Carmichael</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui soal ciri; Soal pemeriksaan; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan Carmichael sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal ciri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal ciri secara tepat dalam rangkaian latihan Carmichael. Pada akhir subbab, pembaca sanggup membedakan soal ciri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan Carmichael.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal ciri dalam latihan Carmichael</li>
    <li>Kerangka: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; dimensi hitung terkait: faktorisasi prima unik dan Euclid-Bezout substitusi mundur</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal ciri, dibaca persis dalam pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — soal ciri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Carmichael, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal ciri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal ciri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan Carmichael yang memuat soal ciri: diketahui dan ditanyakan ditulis lebih dulu, pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell diterapkan pada soal ciri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal ciri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal ciri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan Carmichael dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Soal pemeriksaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal ciri meletakkan bekal bagi seluruh rangkaian latihan Carmichael. Ke depan, hasilnya diteruskan ke "Soal pemeriksaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Soal pemeriksaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal pemeriksaan secara tepat dalam rangkaian latihan Carmichael. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal pemeriksaan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal pemeriksaan dalam latihan Carmichael</li>
    <li>Kerangka: akar primitif, indeks log diskret, dan periode desimal = ordo 10; kerangka kerja terkait: pseudoprima Carmichael 561 dan uji Fermat basis a</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti soal pemeriksaan sebagaimana dirumuskan pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — soal pemeriksaan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Carmichael, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur soal pemeriksaan diringkas oleh pakem cabang berikut: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi soal pemeriksaan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus soal pemeriksaan dari awal sampai akhir: rumusan soal, penerapan pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) pada soal pemeriksaan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data soal pemeriksaan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang soal pemeriksaan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan Carmichael dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal ciri") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal ciri" sebagai bekal masuk; tanpa bekal itu, soal pemeriksaan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil soal pemeriksaan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada soal pemeriksaan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan Carmichael. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan Carmichael. Pada akhir subbab, pembaca sanggup membedakan soal campuran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan Carmichael.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan Carmichael</li>
    <li>Kerangka: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); dimensi hitung terkait: pseudoprima Carmichael 561 dan uji Fermat basis a</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal campuran dipahami mengikuti pakem cabang Teori Bilangan — pseudoprima Carmichael 561 dan uji Fermat basis a. Istilah penyusunnya — soal campuran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan Carmichael. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal campuran bertumpu pada pakem cabang ini: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal campuran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan Carmichael diambil kasus yang memuat soal campuran, lalu soal campuran dikerjakan mengikuti pakem resiprositas kuadratik lemma Gauss dan jacobi komposit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal campuran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal campuran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan Carmichael dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal pemeriksaan") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal pemeriksaan" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan latihan Carmichael dengan pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada soal campuran, kekeliruan khas pembaca adalah tertukar antara soal campuran dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan Carmichael. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pembahasan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan Carmichael</li>
    <li>Kerangka: resiprositas kuadratik lemma Gauss dan jacobi komposit; kerangka kerja terkait: pseudoprima Carmichael 561 dan uji Fermat basis a</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pembahasan dipahami mengikuti pakem cabang Teori Bilangan — pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — pembahasan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Carmichael, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pembahasan bertumpu pada pakem cabang ini: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pembahasan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan Carmichael diambil kasus yang memuat pembahasan, lalu pembahasan dikerjakan mengikuti pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pembahasan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pembahasan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan Carmichael. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Memeriksa kesalahan uji") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kesalahan uji", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan latihan Carmichael dengan pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pembahasan, kekeliruan khas pembaca adalah tertukar antara pembahasan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kesalahan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kesalahan uji secara tepat dalam rangkaian latihan Carmichael. Pada akhir subbab, pembaca sanggup membedakan memeriksa kesalahan uji dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan Carmichael.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kesalahan uji dalam latihan Carmichael</li>
    <li>Kerangka: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; dimensi hitung terkait: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kesalahan uji sebagaimana dirumuskan pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Istilah penyusunnya — memeriksa kesalahan uji — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan Carmichael. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kesalahan uji diringkas oleh pakem cabang berikut: resiprositas kuadratik lemma Gauss dan jacobi komposit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kesalahan uji pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kesalahan uji dari awal sampai akhir: rumusan soal, penerapan pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M pada memeriksa kesalahan uji, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kesalahan uji yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kesalahan uji dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan Carmichael. Ruang subbab sebelumnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, memeriksa kesalahan uji kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan Carmichael untuk dipakai pada bab berikutnya, "Soal cerita menyaring calon prima". Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kesalahan uji sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita menyaring calon prima</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui membaca data; Menguji; Menyimpulkan; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan soal cerita menyaring calon prima sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca data secara tepat dalam rangkaian soal cerita menyaring calon prima. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok membaca data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data dalam soal cerita menyaring calon prima</li>
    <li>Kerangka: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; dimensi hitung terkait: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membaca data sebagaimana dirumuskan pakem cabang Teori Bilangan: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Unsur istilah yang menyusunnya (membaca data) diurai lebih dulu, sebab kekeliruan pada soal cerita menyaring calon prima umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membaca data diringkas oleh pakem cabang berikut: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi membaca data pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus membaca data dari awal sampai akhir: rumusan soal, penerapan pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius pada membaca data, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data membaca data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang membaca data dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita menyaring calon prima. Ruang subbab berikutnya ("Menguji") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca data meletakkan bekal bagi seluruh rangkaian soal cerita menyaring calon prima. Ke depan, hasilnya diteruskan ke "Menguji", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membaca data sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada membaca data rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam soal cerita menyaring calon prima. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Menguji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menguji secara tepat dalam rangkaian soal cerita menyaring calon prima. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menguji dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menguji dalam soal cerita menyaring calon prima</li>
    <li>Kerangka: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; kerangka kerja terkait: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menguji, dibaca persis dalam pakem cabang Teori Bilangan: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Istilah penyusunnya — menguji — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita menyaring calon prima. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menguji.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menguji, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita menyaring calon prima yang memuat menguji: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius diterapkan pada menguji baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menguji diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menguji, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita menyaring calon prima. Ruang subbab sebelumnya ("Membaca data") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca data" sebagai bekal masuk; tanpa bekal itu, menguji kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem pseudoprima Carmichael 561 dan uji Fermat basis a dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menguji ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penurunan tak berhingga, pecahan lanjut konvergen, dan Pell); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian soal cerita menyaring calon prima. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita menyaring calon prima.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam soal cerita menyaring calon prima</li>
    <li>Kerangka: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; dimensi hitung terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita menyaring calon prima. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi soal cerita menyaring calon prima diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini soal cerita menyaring calon prima dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menguji") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menguji" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan soal cerita menyaring calon prima dengan pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan, kekeliruan khas pembaca adalah tertukar antara menyimpulkan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian soal cerita menyaring calon prima. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam soal cerita menyaring calon prima</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; kerangka kerja terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa sebagaimana dirumuskan pakem cabang Teori Bilangan: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Unsur istilah yang menyusunnya (memeriksa) diurai lebih dulu, sebab kekeliruan pada soal cerita menyaring calon prima umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa diringkas oleh pakem cabang berikut: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa dari awal sampai akhir: rumusan soal, penerapan pakem Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p) pada memeriksa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita menyaring calon prima. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian soal cerita menyaring calon prima. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam soal cerita menyaring calon prima</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; dimensi hitung terkait: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Teori Bilangan — faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita menyaring calon prima, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: resiprositas kuadratik lemma Gauss dan jacobi komposit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi soal cerita menyaring calon prima diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem pseudoprima Carmichael 561 dan uji Fermat basis a sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita menyaring calon prima. Ruang subbab sebelumnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal soal cerita menyaring calon prima untuk dipakai pada bab berikutnya, "Menaksir risiko salah simpul". Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan soal cerita menyaring calon prima dengan pakem kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir risiko salah simpul</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh pembanding; Memeriksa kewajaran; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan menaksir risiko salah simpul sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pembanding secara tepat dalam rangkaian menaksir risiko salah simpul. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh pembanding dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pembanding dalam menaksir risiko salah simpul</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; dimensi hitung terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh pembanding dipahami mengikuti pakem cabang Teori Bilangan — teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Pembaca dikenalkan pada kosakata pokoknya — contoh pembanding — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir risiko salah simpul, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh pembanding bertumpu pada pakem cabang ini: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh pembanding dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir risiko salah simpul diambil kasus yang memuat contoh pembanding, lalu contoh pembanding dikerjakan mengikuti pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh pembanding dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh pembanding harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir risiko salah simpul dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa kewajaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh pembanding meletakkan bekal bagi seluruh rangkaian menaksir risiko salah simpul. Ke depan, hasilnya diteruskan ke "Memeriksa kewajaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan menaksir risiko salah simpul dengan pakem pseudoprima Carmichael 561 dan uji Fermat basis a; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh pembanding, kekeliruan khas pembaca adalah tertukar antara contoh pembanding dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kewajaran secara tepat dalam rangkaian menaksir risiko salah simpul. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kewajaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kewajaran dalam menaksir risiko salah simpul</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; kerangka kerja terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kewajaran dipahami mengikuti pakem cabang Teori Bilangan — akar primitif, indeks log diskret, dan periode desimal = ordo 10. Unsur istilah yang menyusunnya (memeriksa kewajaran) diurai lebih dulu, sebab kekeliruan pada menaksir risiko salah simpul umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kewajaran bertumpu pada pakem cabang ini: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kewajaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir risiko salah simpul diambil kasus yang memuat memeriksa kewajaran, lalu memeriksa kewajaran dikerjakan mengikuti pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kewajaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kewajaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir risiko salah simpul dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh pembanding") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pembanding" sebagai bekal masuk; tanpa bekal itu, memeriksa kewajaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan menaksir risiko salah simpul dengan pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian menaksir risiko salah simpul. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam menaksir risiko salah simpul</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); dimensi hitung terkait: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada menaksir risiko salah simpul umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir risiko salah simpul diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir risiko salah simpul. Ruang subbab sebelumnya ("Memeriksa kewajaran") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa kewajaran" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan menaksir risiko salah simpul dengan pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan, kekeliruan khas pembaca adalah tertukar antara menyimpulkan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian menaksir risiko salah simpul. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam menaksir risiko salah simpul</li>
    <li>Kerangka: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius; kerangka kerja terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Teori Bilangan: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada menaksir risiko salah simpul umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir risiko salah simpul yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir risiko salah simpul. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menguji dengan Fermat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menguji dengan Fermat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji dengan Fermat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menguji dengan Fermat secara tepat dalam rangkaian menaksir risiko salah simpul. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menguji dengan Fermat dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menguji dengan Fermat dalam menaksir risiko salah simpul</li>
    <li>Kerangka: akar primitif, indeks log diskret, dan periode desimal = ordo 10; dimensi hitung terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menguji dengan Fermat, dibaca persis dalam pakem cabang Teori Bilangan: pseudoprima Carmichael 561 dan uji Fermat basis a. Pembaca dikenalkan pada kosakata pokoknya — latihan menguji dengan Fermat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir risiko salah simpul, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menguji dengan Fermat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menguji dengan Fermat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir risiko salah simpul yang memuat latihan menguji dengan Fermat: diketahui dan ditanyakan ditulis lebih dulu, pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange diterapkan pada latihan menguji dengan Fermat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menguji dengan Fermat diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menguji dengan Fermat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir risiko salah simpul dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") dan subbab berikutnya ("Memeriksa kesalahan uji") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menguji dengan Fermat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kesalahan uji", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menguji dengan Fermat ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kesalahan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kesalahan uji secara tepat dalam rangkaian menaksir risiko salah simpul. Pada akhir subbab, pembaca sanggup membedakan memeriksa kesalahan uji dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menaksir risiko salah simpul.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kesalahan uji dalam menaksir risiko salah simpul</li>
    <li>Kerangka: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); kerangka kerja terkait: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kesalahan uji dipahami mengikuti pakem cabang Teori Bilangan — faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kesalahan uji — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir risiko salah simpul, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kesalahan uji bertumpu pada pakem cabang ini: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kesalahan uji dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir risiko salah simpul diambil kasus yang memuat memeriksa kesalahan uji, lalu memeriksa kesalahan uji dikerjakan mengikuti pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kesalahan uji dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kesalahan uji harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir risiko salah simpul. Ruang subbab sebelumnya ("Latihan menguji dengan Fermat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menguji dengan Fermat" sebagai bekal masuk; tanpa bekal itu, memeriksa kesalahan uji kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal menaksir risiko salah simpul untuk dipakai pada bab berikutnya, "Pangkat modular cepat". Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan menaksir risiko salah simpul dengan pakem resiprositas kuadratik lemma Gauss dan jacobi komposit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa kesalahan uji, kekeliruan khas pembaca adalah tertukar antara memeriksa kesalahan uji dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pangkat modular cepat</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pangkat modular cepat sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian pangkat modular cepat. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kasus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam pangkat modular cepat</li>
    <li>Kerangka: resiprositas kuadratik lemma Gauss dan jacobi komposit; dimensi hitung terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada pangkat modular cepat umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pangkat modular cepat. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian pangkat modular cepat. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem akar primitif, indeks log diskret, dan periode desimal = ordo 10; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian pangkat modular cepat. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pangkat modular cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam pangkat modular cepat</li>
    <li>Kerangka: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; kerangka kerja terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pangkat modular cepat, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pangkat modular cepat yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem pseudoprima Carmichael 561 dan uji Fermat basis a diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pangkat modular cepat. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian pangkat modular cepat. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pangkat modular cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam pangkat modular cepat</li>
    <li>Kerangka: penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; dimensi hitung terkait: akar primitif, indeks log diskret, dan periode desimal = ordo 10</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pangkat modular cepat, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: faktorisasi prima unik dan Euclid-Bezout substitusi mundur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pangkat modular cepat yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pangkat modular cepat dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian pangkat modular cepat. Pada akhir subbab, pembaca sanggup membedakan mencatat hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pangkat modular cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam pangkat modular cepat</li>
    <li>Kerangka: Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski; kerangka kerja terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Teori Bilangan: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pangkat modular cepat. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: pseudoprima Carmichael 561 dan uji Fermat basis a. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4 pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pangkat modular cepat. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kesalahan uji") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kesalahan uji", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pangkat modular cepat. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pseudoprima Carmichael 561 dan uji Fermat basis a, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kesalahan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kesalahan uji secara tepat dalam rangkaian pangkat modular cepat. Pada akhir subbab, pembaca sanggup membedakan memeriksa kesalahan uji dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pangkat modular cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kesalahan uji dalam pangkat modular cepat</li>
    <li>Kerangka: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4; dimensi hitung terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kesalahan uji dipahami mengikuti pakem cabang Teori Bilangan — kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Istilah penyusunnya — memeriksa kesalahan uji — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pangkat modular cepat. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kesalahan uji bertumpu pada pakem cabang ini: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kesalahan uji dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pangkat modular cepat diambil kasus yang memuat memeriksa kesalahan uji, lalu memeriksa kesalahan uji dikerjakan mengikuti pakem fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kesalahan uji dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kesalahan uji harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pangkat modular cepat dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kesalahan uji kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pangkat modular cepat untuk dipakai pada bab berikutnya, "Kajian kasus pengujian sekumpulan bilangan". Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan pangkat modular cepat dengan pakem resiprositas kuadratik lemma Gauss dan jacobi komposit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa kesalahan uji, kekeliruan khas pembaca adalah tertukar antara memeriksa kesalahan uji dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus pengujian sekumpulan bilangan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler" (Bidang Matematika, cabang Teori Bilangan, kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi). Isi bab bergerak melalui membaca data; Menguji; Menyimpulkan; Menyusun laporan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kajian kasus pengujian sekumpulan bilangan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca data secara tepat dalam rangkaian kajian kasus pengujian sekumpulan bilangan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil membaca data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data dalam kajian kasus pengujian sekumpulan bilangan</li>
    <li>Kerangka: faktorisasi prima unik dan Euclid-Bezout substitusi mundur; dimensi hitung terkait: residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: membaca data dipahami mengikuti pakem cabang Teori Bilangan — fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Istilah penyusunnya — membaca data — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus pengujian sekumpulan bilangan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada membaca data bertumpu pada pakem cabang ini: resiprositas kuadratik lemma Gauss dan jacobi komposit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal membaca data dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus pengujian sekumpulan bilangan diambil kasus yang memuat membaca data, lalu membaca data dikerjakan mengikuti pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data membaca data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga membaca data harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus pengujian sekumpulan bilangan. Ruang subbab berikutnya ("Menguji") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca data meletakkan bekal bagi seluruh rangkaian kajian kasus pengujian sekumpulan bilangan. Ke depan, hasilnya diteruskan ke "Menguji", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan kajian kasus pengujian sekumpulan bilangan dengan pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Menguji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menguji secara tepat dalam rangkaian kajian kasus pengujian sekumpulan bilangan. Pada akhir subbab, pembaca sanggup membedakan menguji dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kajian kasus pengujian sekumpulan bilangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menguji dalam kajian kasus pengujian sekumpulan bilangan</li>
    <li>Kerangka: pseudoprima Carmichael 561 dan uji Fermat basis a; kerangka kerja terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menguji, dibaca persis dalam pakem cabang Teori Bilangan: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Unsur istilah yang menyusunnya (menguji) diurai lebih dulu, sebab kekeliruan pada kajian kasus pengujian sekumpulan bilangan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: akar primitif, indeks log diskret, dan periode desimal = ordo 10. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menguji.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menguji, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus pengujian sekumpulan bilangan yang memuat menguji: diketahui dan ditanyakan ditulis lebih dulu, pakem residu kuadratik kriteria Euler dan Legendre (-1/p), (2/p) diterapkan pada menguji baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menguji diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menguji, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus pengujian sekumpulan bilangan. Ruang subbab sebelumnya ("Membaca data") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca data" sebagai bekal masuk; tanpa bekal itu, menguji kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teori Bilangan, pokok ini bertumpu pada pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menguji ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (akar primitif, indeks log diskret, dan periode desimal = ordo 10); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian kajian kasus pengujian sekumpulan bilangan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam kajian kasus pengujian sekumpulan bilangan</li>
    <li>Kerangka: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular; dimensi hitung terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Teori Bilangan — fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada kajian kasus pengujian sekumpulan bilangan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus pengujian sekumpulan bilangan diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem penurunan tak berhingga, pecahan lanjut konvergen, dan Pell sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus pengujian sekumpulan bilangan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menguji") dan subbab berikutnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menguji" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyusun laporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan kajian kasus pengujian sekumpulan bilangan dengan pakem parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan, kekeliruan khas pembaca adalah tertukar antara menyimpulkan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun laporan secara tepat dalam rangkaian kajian kasus pengujian sekumpulan bilangan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyusun laporan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun laporan dalam kajian kasus pengujian sekumpulan bilangan</li>
    <li>Kerangka: teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; kerangka kerja terkait: resiprositas kuadratik lemma Gauss dan jacobi komposit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyusun laporan dipahami mengikuti pakem cabang Teori Bilangan — fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Istilah penyusunnya — menyusun laporan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus pengujian sekumpulan bilangan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyusun laporan bertumpu pada pakem cabang ini: kongruensi linier ax=b: solusi tunggal bila gcd(a,n)=1; invers modular. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyusun laporan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus pengujian sekumpulan bilangan diambil kasus yang memuat menyusun laporan, lalu menyusun laporan dikerjakan mengikuti pakem Z[i] norma a^2+b^2; Z[akar -5] gagal faktorisasi unik; Minkowski sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyusun laporan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyusun laporan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus pengujian sekumpulan bilangan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, menyusun laporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teori Bilangan, subbab ini menempati simpul yang menghubungkan kajian kasus pengujian sekumpulan bilangan dengan pakem teorema sisa Tiongkok: modulus koprima berpasangan, solusi tunggal mod M; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyusun laporan, kekeliruan khas pembaca adalah tertukar antara menyusun laporan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian kajian kasus pengujian sekumpulan bilangan. Pada akhir subbab, pembaca sanggup membedakan mencatat hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kajian kasus pengujian sekumpulan bilangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam kajian kasus pengujian sekumpulan bilangan</li>
    <li>Kerangka: Fermat kecil, Wilson, Euler phi multiplikatif phi(n)=n produk (1-1/p); dimensi hitung terkait: parametrik Diophantine, tripel Pythagoras, dan empat kuadrat Lagrange</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Teori Bilangan: fungsi tau-sigma, bilangan sempurna-Mersenne, dan inversi Möbius. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada kajian kasus pengujian sekumpulan bilangan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Di sini kajian kasus pengujian sekumpulan bilangan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun laporan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi. Kedudukan subbab ini pada cabang Teori Bilangan ditopang oleh pakem faktorisasi prima unik dan Euclid-Bezout substitusi mundur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kajian kasus pengujian sekumpulan bilangan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem algoritma pembagian: sisa 0 &lt;= r &lt; b tunggal; kuadrat sisa 0 atau 1 mod 4, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>
