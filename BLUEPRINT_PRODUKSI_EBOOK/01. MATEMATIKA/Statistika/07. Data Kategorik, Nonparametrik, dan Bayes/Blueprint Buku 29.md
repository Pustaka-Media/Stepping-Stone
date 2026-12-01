<h1>Regresi Logistik dan Model Linier Terumumkan</h1>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> regresi logistik, model log-linear, regresi Poisson, dan pengantar model linier terumumkan. Regresi kuadrat terkecil menjadi milik rumpun 05, teori maksimum likelihood menjadi milik Buku 10, pembelajaran mesin berat menjadi milik bidang Ilmu Komputer.</p>

<details>
<summary><h2>Bab 1: Gagasan regresi untuk respon biner</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui hasil dua kategori; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gagasan regresi untuk respon biner sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Hasil dua kategori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hasil dua kategori secara tepat dalam rangkaian gagasan regresi untuk respon biner. Pada akhir subbab, pembaca sanggup membedakan hasil dua kategori dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan regresi untuk respon biner.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok hasil dua kategori dalam gagasan regresi untuk respon biner</li>
    <li>Kerangka: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku; dimensi hitung terkait: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti hasil dua kategori sebagaimana dirumuskan pakem cabang Statistika: metode momen lawan MLE maksimumkan L(theta) via log L. Unsur istilah yang menyusunnya (hasil dua kategori) diurai lebih dulu, sebab kekeliruan pada gagasan regresi untuk respon biner umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur hasil dua kategori diringkas oleh pakem cabang berikut: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi hasil dua kategori pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus hasil dua kategori dari awal sampai akhir: rumusan soal, penerapan pakem statistik deskriptif lawan inferensial: generalisasi tak pasti pada hasil dua kategori, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data hasil dua kategori yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang hasil dua kategori dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan regresi untuk respon biner dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, hasil dua kategori meletakkan bekal bagi seluruh rangkaian gagasan regresi untuk respon biner. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil hasil dua kategori sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian gagasan regresi untuk respon biner. Pada akhir subbab, pembaca sanggup membedakan contoh kasus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan regresi untuk respon biner.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam gagasan regresi untuk respon biner</li>
    <li>Kerangka: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar; kerangka kerja terkait: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan regresi untuk respon biner. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: penduga tak bias, efisien, konsisten, dan cukup. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan regresi untuk respon biner yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan regresi untuk respon biner. Ruang subbab sebelumnya ("Hasil dua kategori") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hasil dua kategori" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem data miring ke median-IQR, data simetris ke rata-rata-simpangan baku dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian gagasan regresi untuk respon biner. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam gagasan regresi untuk respon biner</li>
    <li>Kerangka: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT; dimensi hitung terkait: metode momen lawan MLE maksimumkan L(theta) via log L</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Statistika — EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan regresi untuk respon biner. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: bootstrap ambil ulang dengan pengembalian dan uji permutasi label. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan regresi untuk respon biner diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan regresi untuk respon biner. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan gagasan regresi untuk respon biner dengan pakem statistik deskriptif lawan inferensial: generalisasi tak pasti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian gagasan regresi untuk respon biner. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam gagasan regresi untuk respon biner</li>
    <li>Kerangka: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio; kerangka kerja terkait: metode momen lawan MLE maksimumkan L(theta) via log L</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Statistika: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada gagasan regresi untuk respon biner umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: metode momen lawan MLE maksimumkan L(theta) via log L. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan regresi untuk respon biner yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem data miring ke median-IQR, data simetris ke rata-rata-simpangan baku diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan regresi untuk respon biner. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menyusun model peluang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun model peluang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun model peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun model peluang secara tepat dalam rangkaian gagasan regresi untuk respon biner. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menyusun model peluang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun model peluang dalam gagasan regresi untuk respon biner</li>
    <li>Kerangka: metode momen lawan MLE maksimumkan L(theta) via log L; dimensi hitung terkait: metode momen lawan MLE maksimumkan L(theta) via log L</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menyusun model peluang, dibaca persis dalam pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Unsur istilah yang menyusunnya (latihan menyusun model peluang) diurai lebih dulu, sebab kekeliruan pada gagasan regresi untuk respon biner umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menyusun model peluang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menyusun model peluang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan regresi untuk respon biner yang memuat latihan menyusun model peluang: diketahui dan ditanyakan ditulis lebih dulu, pakem penduga tak bias, efisien, konsisten, dan cukup diterapkan pada latihan menyusun model peluang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menyusun model peluang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menyusun model peluang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan regresi untuk respon biner dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kelayakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, latihan menyusun model peluang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kelayakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menyusun model peluang ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kelayakan secara tepat dalam rangkaian gagasan regresi untuk respon biner. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kelayakan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kelayakan dalam gagasan regresi untuk respon biner</li>
    <li>Kerangka: penduga tak bias, efisien, konsisten, dan cukup; kerangka kerja terkait: penduga tak bias, efisien, konsisten, dan cukup</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kelayakan, dibaca persis dalam pakem cabang Statistika: penduga tak bias, efisien, konsisten, dan cukup. Istilah penyusunnya — memeriksa kelayakan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan regresi untuk respon biner. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: metode momen lawan MLE maksimumkan L(theta) via log L. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kelayakan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kelayakan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan regresi untuk respon biner yang memuat memeriksa kelayakan: diketahui dan ditanyakan ditulis lebih dulu, pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah diterapkan pada memeriksa kelayakan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kelayakan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kelayakan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan regresi untuk respon biner dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menyusun model peluang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun model peluang" sebagai bekal masuk; tanpa bekal itu, memeriksa kelayakan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gagasan regresi untuk respon biner untuk dipakai pada bab berikutnya, "Hubungan peluang dan logaritma odds". Pada peta cabang Statistika, pokok ini bertumpu pada pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Hubungan peluang dan logaritma odds</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui odds dan logit; Contoh mengubah peluang ke logit; Memeriksa rentang logit; Menyimpulkan tafsiran logit. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan hubungan peluang dan logaritma odds sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Odds dan logit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan odds dan logit secara tepat dalam rangkaian hubungan peluang dan logaritma odds. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok odds tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok odds dalam hubungan peluang dan logaritma odds</li>
    <li>Pokok logit pada subbab ini</li>
    <li>Kerangka: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval; dimensi hitung terkait: penduga tak bias, efisien, konsisten, dan cukup</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: odds dan logit dipahami mengikuti pakem cabang Statistika — SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Unsur istilah yang menyusunnya (odds; logit) diurai lebih dulu, sebab kekeliruan pada hubungan peluang dan logaritma odds umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada odds dan logit bertumpu pada pakem cabang ini: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal odds dan logit dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hubungan peluang dan logaritma odds diambil kasus yang memuat odds, lalu odds dan logit dikerjakan mengikuti pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data odds dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga odds dan logit harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam hubungan peluang dan logaritma odds. Ruang subbab berikutnya ("Contoh mengubah peluang ke logit") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, odds dan logit meletakkan bekal bagi seluruh rangkaian hubungan peluang dan logaritma odds. Ke depan, hasilnya diteruskan ke "Contoh mengubah peluang ke logit", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan hubungan peluang dan logaritma odds dengan pakem penduga tak bias, efisien, konsisten, dan cukup; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh mengubah peluang ke logit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh mengubah peluang ke logit secara tepat dalam rangkaian hubungan peluang dan logaritma odds. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh mengubah peluang ke logit — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh mengubah peluang ke logit dalam hubungan peluang dan logaritma odds</li>
    <li>Kerangka: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta; kerangka kerja terkait: penduga tak bias, efisien, konsisten, dan cukup</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh mengubah peluang ke logit sebagaimana dirumuskan pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Unsur istilah yang menyusunnya (contoh mengubah peluang ke logit) diurai lebih dulu, sebab kekeliruan pada hubungan peluang dan logaritma odds umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh mengubah peluang ke logit diringkas oleh pakem cabang berikut: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh mengubah peluang ke logit pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh mengubah peluang ke logit dari awal sampai akhir: rumusan soal, penerapan pakem EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar pada contoh mengubah peluang ke logit, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh mengubah peluang ke logit yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh mengubah peluang ke logit dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam hubungan peluang dan logaritma odds. Ruang subbab sebelumnya ("Odds dan logit") dan subbab berikutnya ("Memeriksa rentang logit") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Odds dan logit" sebagai bekal masuk; tanpa bekal itu, contoh mengubah peluang ke logit kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa rentang logit", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem statistik deskriptif lawan inferensial: generalisasi tak pasti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh mengubah peluang ke logit sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh mengubah peluang ke logit rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam hubungan peluang dan logaritma odds. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa rentang logit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa rentang logit secara tepat dalam rangkaian hubungan peluang dan logaritma odds. Pada akhir subbab, pembaca sanggup membedakan memeriksa rentang logit dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam hubungan peluang dan logaritma odds.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa rentang logit dalam hubungan peluang dan logaritma odds</li>
    <li>Kerangka: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah; dimensi hitung terkait: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa rentang logit dipahami mengikuti pakem cabang Statistika — SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Istilah penyusunnya — memeriksa rentang logit — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hubungan peluang dan logaritma odds. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa rentang logit bertumpu pada pakem cabang ini: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa rentang logit dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hubungan peluang dan logaritma odds diambil kasus yang memuat memeriksa rentang logit, lalu memeriksa rentang logit dikerjakan mengikuti pakem penduga tak bias, efisien, konsisten, dan cukup sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa rentang logit dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa rentang logit harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hubungan peluang dan logaritma odds. Ruang subbab sebelumnya ("Contoh mengubah peluang ke logit") dan subbab berikutnya ("Menyimpulkan tafsiran logit") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh mengubah peluang ke logit" sebagai bekal masuk; tanpa bekal itu, memeriksa rentang logit kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan tafsiran logit", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan hubungan peluang dan logaritma odds dengan pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan tafsiran logit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan tafsiran logit secara tepat dalam rangkaian hubungan peluang dan logaritma odds. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan tafsiran logit tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan tafsiran logit dalam hubungan peluang dan logaritma odds</li>
    <li>Kerangka: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey; kerangka kerja terkait: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan tafsiran logit, dibaca persis dalam pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Unsur istilah yang menyusunnya (menyimpulkan tafsiran logit) diurai lebih dulu, sebab kekeliruan pada hubungan peluang dan logaritma odds umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan tafsiran logit.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan tafsiran logit, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hubungan peluang dan logaritma odds yang memuat menyimpulkan tafsiran logit: diketahui dan ditanyakan ditulis lebih dulu, pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio diterapkan pada menyimpulkan tafsiran logit baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan tafsiran logit diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan tafsiran logit, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hubungan peluang dan logaritma odds. Ruang subbab sebelumnya ("Memeriksa rentang logit") dan subbab berikutnya ("Memeriksa kelayakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa rentang logit" sebagai bekal masuk; tanpa bekal itu, menyimpulkan tafsiran logit kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kelayakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kelayakan secara tepat dalam rangkaian hubungan peluang dan logaritma odds. Pada akhir subbab, pembaca sanggup membedakan memeriksa kelayakan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam hubungan peluang dan logaritma odds.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kelayakan dalam hubungan peluang dan logaritma odds</li>
    <li>Kerangka: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio; dimensi hitung terkait: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kelayakan dipahami mengikuti pakem cabang Statistika — khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kelayakan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hubungan peluang dan logaritma odds, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kelayakan bertumpu pada pakem cabang ini: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kelayakan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hubungan peluang dan logaritma odds diambil kasus yang memuat memeriksa kelayakan, lalu memeriksa kelayakan dikerjakan mengikuti pakem statistik deskriptif lawan inferensial: generalisasi tak pasti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kelayakan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kelayakan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hubungan peluang dan logaritma odds. Ruang subbab sebelumnya ("Menyimpulkan tafsiran logit") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan tafsiran logit" sebagai bekal masuk; tanpa bekal itu, memeriksa kelayakan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal hubungan peluang dan logaritma odds untuk dipakai pada bab berikutnya, "Bentuk model logistik". Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan hubungan peluang dan logaritma odds dengan pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa kelayakan, kekeliruan khas pembaca adalah tertukar antara memeriksa kelayakan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Bentuk model logistik</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui bentuk linear pada skala logit; Contoh kurva logistik; Memeriksa bentuk kurva; Menyimpulkan bentuk model. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bentuk model logistik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bentuk linear pada skala logit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bentuk linear pada skala logit secara tepat dalam rangkaian bentuk model logistik. Pada akhir subbab, pembaca sanggup membedakan bentuk linear pada skala logit dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bentuk model logistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bentuk linear pada skala logit dalam bentuk model logistik</li>
    <li>Kerangka: bootstrap ambil ulang dengan pengembalian dan uji permutasi label; dimensi hitung terkait: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bentuk linear pada skala logit sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Pembaca dikenalkan pada kosakata pokoknya — bentuk linear pada skala logit — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bentuk model logistik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bentuk linear pada skala logit diringkas oleh pakem cabang berikut: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bentuk linear pada skala logit pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bentuk linear pada skala logit dari awal sampai akhir: rumusan soal, penerapan pakem statistik deskriptif lawan inferensial: generalisasi tak pasti pada bentuk linear pada skala logit, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bentuk linear pada skala logit yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bentuk linear pada skala logit dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bentuk model logistik. Ruang subbab berikutnya ("Contoh kurva logistik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bentuk linear pada skala logit meletakkan bekal bagi seluruh rangkaian bentuk model logistik. Ke depan, hasilnya diteruskan ke "Contoh kurva logistik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bentuk linear pada skala logit sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bentuk linear pada skala logit rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bentuk model logistik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kurva logistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kurva logistik secara tepat dalam rangkaian bentuk model logistik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kurva logistik tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kurva logistik dalam bentuk model logistik</li>
    <li>Kerangka: statistik deskriptif lawan inferensial: generalisasi tak pasti; kerangka kerja terkait: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kurva logistik dipahami mengikuti pakem cabang Statistika — khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Unsur istilah yang menyusunnya (contoh kurva logistik) diurai lebih dulu, sebab kekeliruan pada bentuk model logistik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kurva logistik bertumpu pada pakem cabang ini: metode momen lawan MLE maksimumkan L(theta) via log L. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kurva logistik dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bentuk model logistik diambil kasus yang memuat contoh kurva logistik, lalu contoh kurva logistik dikerjakan mengikuti pakem statistik deskriptif lawan inferensial: generalisasi tak pasti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kurva logistik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kurva logistik harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bentuk model logistik. Ruang subbab sebelumnya ("Bentuk linear pada skala logit") dan subbab berikutnya ("Memeriksa bentuk kurva") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bentuk linear pada skala logit" sebagai bekal masuk; tanpa bekal itu, contoh kurva logistik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa bentuk kurva", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan bentuk model logistik dengan pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa bentuk kurva</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa bentuk kurva secara tepat dalam rangkaian bentuk model logistik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa bentuk kurva tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa bentuk kurva dalam bentuk model logistik</li>
    <li>Kerangka: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku; dimensi hitung terkait: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa bentuk kurva dipahami mengikuti pakem cabang Statistika — khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Unsur istilah yang menyusunnya (memeriksa bentuk kurva) diurai lebih dulu, sebab kekeliruan pada bentuk model logistik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa bentuk kurva bertumpu pada pakem cabang ini: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa bentuk kurva dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bentuk model logistik diambil kasus yang memuat memeriksa bentuk kurva, lalu memeriksa bentuk kurva dikerjakan mengikuti pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa bentuk kurva dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa bentuk kurva harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bentuk model logistik. Ruang subbab sebelumnya ("Contoh kurva logistik") dan subbab berikutnya ("Menyimpulkan bentuk model") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kurva logistik" sebagai bekal masuk; tanpa bekal itu, memeriksa bentuk kurva kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan bentuk model", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan bentuk model logistik dengan pakem statistik deskriptif lawan inferensial: generalisasi tak pasti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan bentuk model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan bentuk model secara tepat dalam rangkaian bentuk model logistik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan bentuk model tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan bentuk model dalam bentuk model logistik</li>
    <li>Kerangka: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar; kerangka kerja terkait: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan bentuk model, dibaca persis dalam pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Istilah penyusunnya — menyimpulkan bentuk model — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bentuk model logistik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan bentuk model.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan bentuk model, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bentuk model logistik yang memuat menyimpulkan bentuk model: diketahui dan ditanyakan ditulis lebih dulu, pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval diterapkan pada menyimpulkan bentuk model baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan bentuk model diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan bentuk model, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bentuk model logistik. Ruang subbab sebelumnya ("Memeriksa bentuk kurva") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa bentuk kurva" sebagai bekal masuk; tanpa bekal itu, menyimpulkan bentuk model kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian bentuk model logistik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam bentuk model logistik</li>
    <li>Kerangka: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT; dimensi hitung terkait: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bentuk model logistik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bentuk model logistik yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem data miring ke median-IQR, data simetris ke rata-rata-simpangan baku diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bentuk model logistik. Ruang subbab sebelumnya ("Menyimpulkan bentuk model") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan bentuk model" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bentuk model logistik untuk dipakai pada bab berikutnya, "Pendugaan koefisien logistik". Pada peta cabang Statistika, pokok ini bertumpu pada pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mencatat hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pendugaan koefisien logistik</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui kemungkinan maksimum untuk respon biner; Contoh taksiran satu peubah; Memeriksa hasil taksiran logistik; Menyimpulkan sifat taksiran. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendugaan koefisien logistik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kemungkinan maksimum untuk respon biner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kemungkinan maksimum untuk respon biner secara tepat dalam rangkaian pendugaan koefisien logistik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kemungkinan maksimum untuk respon biner — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kemungkinan maksimum untuk respon biner dalam pendugaan koefisien logistik</li>
    <li>Kerangka: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio; dimensi hitung terkait: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kemungkinan maksimum untuk respon biner dipahami mengikuti pakem cabang Statistika — khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Unsur istilah yang menyusunnya (kemungkinan maksimum untuk respon biner) diurai lebih dulu, sebab kekeliruan pada pendugaan koefisien logistik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kemungkinan maksimum untuk respon biner bertumpu pada pakem cabang ini: statistik deskriptif lawan inferensial: generalisasi tak pasti. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kemungkinan maksimum untuk respon biner dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendugaan koefisien logistik diambil kasus yang memuat kemungkinan maksimum untuk respon biner, lalu kemungkinan maksimum untuk respon biner dikerjakan mengikuti pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kemungkinan maksimum untuk respon biner dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kemungkinan maksimum untuk respon biner harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendugaan koefisien logistik. Ruang subbab berikutnya ("Contoh taksiran satu peubah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kemungkinan maksimum untuk respon biner meletakkan bekal bagi seluruh rangkaian pendugaan koefisien logistik. Ke depan, hasilnya diteruskan ke "Contoh taksiran satu peubah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan pendugaan koefisien logistik dengan pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh taksiran satu peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh taksiran satu peubah secara tepat dalam rangkaian pendugaan koefisien logistik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh taksiran satu peubah dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh taksiran satu peubah dalam pendugaan koefisien logistik</li>
    <li>Kerangka: metode momen lawan MLE maksimumkan L(theta) via log L; kerangka kerja terkait: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh taksiran satu peubah dipahami mengikuti pakem cabang Statistika — khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Pembaca dikenalkan pada kosakata pokoknya — contoh taksiran satu peubah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendugaan koefisien logistik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh taksiran satu peubah bertumpu pada pakem cabang ini: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh taksiran satu peubah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendugaan koefisien logistik diambil kasus yang memuat contoh taksiran satu peubah, lalu contoh taksiran satu peubah dikerjakan mengikuti pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh taksiran satu peubah dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh taksiran satu peubah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendugaan koefisien logistik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Kemungkinan maksimum untuk respon biner") dan subbab berikutnya ("Memeriksa hasil taksiran logistik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kemungkinan maksimum untuk respon biner" sebagai bekal masuk; tanpa bekal itu, contoh taksiran satu peubah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil taksiran logistik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan pendugaan koefisien logistik dengan pakem data miring ke median-IQR, data simetris ke rata-rata-simpangan baku; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh taksiran satu peubah, kekeliruan khas pembaca adalah tertukar antara contoh taksiran satu peubah dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil taksiran logistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil taksiran logistik secara tepat dalam rangkaian pendugaan koefisien logistik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil taksiran logistik dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil taksiran logistik dalam pendugaan koefisien logistik</li>
    <li>Kerangka: penduga tak bias, efisien, konsisten, dan cukup; dimensi hitung terkait: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil taksiran logistik sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Istilah penyusunnya — memeriksa hasil taksiran logistik — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendugaan koefisien logistik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil taksiran logistik diringkas oleh pakem cabang berikut: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil taksiran logistik pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil taksiran logistik dari awal sampai akhir: rumusan soal, penerapan pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio pada memeriksa hasil taksiran logistik, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil taksiran logistik yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil taksiran logistik dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendugaan koefisien logistik. Ruang subbab sebelumnya ("Contoh taksiran satu peubah") dan subbab berikutnya ("Menyimpulkan sifat taksiran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh taksiran satu peubah" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil taksiran logistik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan sifat taksiran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem statistik deskriptif lawan inferensial: generalisasi tak pasti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil taksiran logistik sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa hasil taksiran logistik rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendugaan koefisien logistik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan sifat taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan sifat taksiran secara tepat dalam rangkaian pendugaan koefisien logistik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan sifat taksiran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan sifat taksiran dalam pendugaan koefisien logistik</li>
    <li>Kerangka: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval; kerangka kerja terkait: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sifat taksiran sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Unsur istilah yang menyusunnya (menyimpulkan sifat taksiran) diurai lebih dulu, sebab kekeliruan pada pendugaan koefisien logistik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan sifat taksiran diringkas oleh pakem cabang berikut: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan sifat taksiran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan sifat taksiran dari awal sampai akhir: rumusan soal, penerapan pakem statistik deskriptif lawan inferensial: generalisasi tak pasti pada menyimpulkan sifat taksiran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan sifat taksiran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan sifat taksiran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendugaan koefisien logistik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil taksiran logistik") dan subbab berikutnya ("Latihan menyusun model peluang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil taksiran logistik" sebagai bekal masuk; tanpa bekal itu, menyimpulkan sifat taksiran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun model peluang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sifat taksiran sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyimpulkan sifat taksiran rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendugaan koefisien logistik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun model peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun model peluang secara tepat dalam rangkaian pendugaan koefisien logistik. Pada akhir subbab, pembaca sanggup membedakan latihan menyusun model peluang dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendugaan koefisien logistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun model peluang dalam pendugaan koefisien logistik</li>
    <li>Kerangka: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta; dimensi hitung terkait: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menyusun model peluang sebagaimana dirumuskan pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Istilah penyusunnya — latihan menyusun model peluang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendugaan koefisien logistik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menyusun model peluang diringkas oleh pakem cabang berikut: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menyusun model peluang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menyusun model peluang dari awal sampai akhir: rumusan soal, penerapan pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah pada latihan menyusun model peluang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menyusun model peluang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menyusun model peluang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendugaan koefisien logistik. Ruang subbab sebelumnya ("Menyimpulkan sifat taksiran") dan subbab berikutnya ("Memeriksa kelayakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan sifat taksiran" sebagai bekal masuk; tanpa bekal itu, latihan menyusun model peluang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kelayakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menyusun model peluang sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menyusun model peluang rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendugaan koefisien logistik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kelayakan secara tepat dalam rangkaian pendugaan koefisien logistik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kelayakan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kelayakan dalam pendugaan koefisien logistik</li>
    <li>Kerangka: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah; kerangka kerja terkait: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kelayakan sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kelayakan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendugaan koefisien logistik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kelayakan diringkas oleh pakem cabang berikut: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kelayakan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kelayakan dari awal sampai akhir: rumusan soal, penerapan pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT pada memeriksa kelayakan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kelayakan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kelayakan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendugaan koefisien logistik. Ruang subbab sebelumnya ("Latihan menyusun model peluang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun model peluang" sebagai bekal masuk; tanpa bekal itu, memeriksa kelayakan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendugaan koefisien logistik untuk dipakai pada bab berikutnya, "Tafsiran rasio odds". Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem statistik deskriptif lawan inferensial: generalisasi tak pasti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kelayakan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa kelayakan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendugaan koefisien logistik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Tafsiran rasio odds</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui rasio odds dari koefisien; Contoh tafsir rasio odds; Memeriksa arah rasio odds; Menyimpulkan tafsiran. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tafsiran rasio odds sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Rasio odds dari koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasio odds dari koefisien secara tepat dalam rangkaian tafsiran rasio odds. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai rasio odds dari koefisien — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok rasio odds dari koefisien dalam tafsiran rasio odds</li>
    <li>Kerangka: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey; dimensi hitung terkait: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rasio odds dari koefisien sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Unsur istilah yang menyusunnya (rasio odds dari koefisien) diurai lebih dulu, sebab kekeliruan pada tafsiran rasio odds umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rasio odds dari koefisien diringkas oleh pakem cabang berikut: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rasio odds dari koefisien pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rasio odds dari koefisien dari awal sampai akhir: rumusan soal, penerapan pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey pada rasio odds dari koefisien, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rasio odds dari koefisien yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rasio odds dari koefisien dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tafsiran rasio odds. Ruang subbab berikutnya ("Contoh tafsir rasio odds") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, rasio odds dari koefisien meletakkan bekal bagi seluruh rangkaian tafsiran rasio odds. Ke depan, hasilnya diteruskan ke "Contoh tafsir rasio odds", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rasio odds dari koefisien sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada rasio odds dari koefisien rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam tafsiran rasio odds. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Contoh tafsir rasio odds</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh tafsir rasio odds secara tepat dalam rangkaian tafsiran rasio odds. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh tafsir rasio odds tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh tafsir rasio odds dalam tafsiran rasio odds</li>
    <li>Kerangka: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio; kerangka kerja terkait: bootstrap ambil ulang dengan pengembalian dan uji permutasi label</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh tafsir rasio odds, dibaca persis dalam pakem cabang Statistika: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Unsur istilah yang menyusunnya (contoh tafsir rasio odds) diurai lebih dulu, sebab kekeliruan pada tafsiran rasio odds umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh tafsir rasio odds.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh tafsir rasio odds, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tafsiran rasio odds yang memuat contoh tafsir rasio odds: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta diterapkan pada contoh tafsir rasio odds baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh tafsir rasio odds diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh tafsir rasio odds, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tafsiran rasio odds. Ruang subbab sebelumnya ("Rasio odds dari koefisien") dan subbab berikutnya ("Memeriksa arah rasio odds") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Rasio odds dari koefisien" sebagai bekal masuk; tanpa bekal itu, contoh tafsir rasio odds kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa arah rasio odds", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa arah rasio odds</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa arah rasio odds secara tepat dalam rangkaian tafsiran rasio odds. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa arah rasio odds dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa arah rasio odds dalam tafsiran rasio odds</li>
    <li>Kerangka: bootstrap ambil ulang dengan pengembalian dan uji permutasi label; dimensi hitung terkait: bootstrap ambil ulang dengan pengembalian dan uji permutasi label</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa arah rasio odds dipahami mengikuti pakem cabang Statistika — sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Pembaca dikenalkan pada kosakata pokoknya — memeriksa arah rasio odds — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tafsiran rasio odds, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa arah rasio odds bertumpu pada pakem cabang ini: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa arah rasio odds dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tafsiran rasio odds diambil kasus yang memuat memeriksa arah rasio odds, lalu memeriksa arah rasio odds dikerjakan mengikuti pakem data miring ke median-IQR, data simetris ke rata-rata-simpangan baku sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa arah rasio odds dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa arah rasio odds harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tafsiran rasio odds dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh tafsir rasio odds") dan subbab berikutnya ("Menyimpulkan tafsiran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh tafsir rasio odds" sebagai bekal masuk; tanpa bekal itu, memeriksa arah rasio odds kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan tafsiran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan tafsiran rasio odds dengan pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan tafsiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan tafsiran secara tepat dalam rangkaian tafsiran rasio odds. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan tafsiran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan tafsiran dalam tafsiran rasio odds</li>
    <li>Kerangka: statistik deskriptif lawan inferensial: generalisasi tak pasti; kerangka kerja terkait: bootstrap ambil ulang dengan pengembalian dan uji permutasi label</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan tafsiran sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Istilah penyusunnya — menyimpulkan tafsiran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tafsiran rasio odds. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan tafsiran diringkas oleh pakem cabang berikut: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan tafsiran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan tafsiran dari awal sampai akhir: rumusan soal, penerapan pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval pada menyimpulkan tafsiran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan tafsiran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan tafsiran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tafsiran rasio odds. Ruang subbab sebelumnya ("Memeriksa arah rasio odds") dan subbab berikutnya ("Memeriksa kelayakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa arah rasio odds" sebagai bekal masuk; tanpa bekal itu, menyimpulkan tafsiran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kelayakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem bootstrap ambil ulang dengan pengembalian dan uji permutasi label; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan tafsiran sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyimpulkan tafsiran rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam tafsiran rasio odds. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kelayakan secara tepat dalam rangkaian tafsiran rasio odds. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kelayakan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kelayakan dalam tafsiran rasio odds</li>
    <li>Kerangka: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku; dimensi hitung terkait: statistik deskriptif lawan inferensial: generalisasi tak pasti</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kelayakan sebagaimana dirumuskan pakem cabang Statistika: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Unsur istilah yang menyusunnya (memeriksa kelayakan) diurai lebih dulu, sebab kekeliruan pada tafsiran rasio odds umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kelayakan diringkas oleh pakem cabang berikut: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kelayakan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kelayakan dari awal sampai akhir: rumusan soal, penerapan pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah pada memeriksa kelayakan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kelayakan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kelayakan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tafsiran rasio odds dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan tafsiran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan tafsiran" sebagai bekal masuk; tanpa bekal itu, memeriksa kelayakan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal tafsiran rasio odds untuk dipakai pada bab berikutnya, "Uji keberartian koefisien". Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem metode momen lawan MLE maksimumkan L(theta) via log L; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kelayakan sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Uji keberartian koefisien</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui uji Wald koefisien logistik; Contoh uji satu koefisien; Memeriksa nilai Wald; Menyimpulkan keberartian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan uji keberartian koefisien sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Uji Wald koefisien logistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji Wald koefisien logistik secara tepat dalam rangkaian uji keberartian koefisien. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok uji Wald koefisien logistik tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok uji Wald koefisien logistik dalam uji keberartian koefisien</li>
    <li>Kerangka: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar; dimensi hitung terkait: statistik deskriptif lawan inferensial: generalisasi tak pasti</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: uji Wald koefisien logistik dipahami mengikuti pakem cabang Statistika — khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Unsur istilah yang menyusunnya (uji Wald koefisien logistik) diurai lebih dulu, sebab kekeliruan pada uji keberartian koefisien umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada uji Wald koefisien logistik bertumpu pada pakem cabang ini: statistik deskriptif lawan inferensial: generalisasi tak pasti. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal uji Wald koefisien logistik dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi uji keberartian koefisien diambil kasus yang memuat uji Wald koefisien logistik, lalu uji Wald koefisien logistik dikerjakan mengikuti pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data uji Wald koefisien logistik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga uji Wald koefisien logistik harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam uji keberartian koefisien. Ruang subbab berikutnya ("Contoh uji satu koefisien") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, uji Wald koefisien logistik meletakkan bekal bagi seluruh rangkaian uji keberartian koefisien. Ke depan, hasilnya diteruskan ke "Contoh uji satu koefisien", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan uji keberartian koefisien dengan pakem penduga tak bias, efisien, konsisten, dan cukup; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh uji satu koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh uji satu koefisien secara tepat dalam rangkaian uji keberartian koefisien. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh uji satu koefisien tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh uji satu koefisien dalam uji keberartian koefisien</li>
    <li>Kerangka: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT; kerangka kerja terkait: statistik deskriptif lawan inferensial: generalisasi tak pasti</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh uji satu koefisien sebagaimana dirumuskan pakem cabang Statistika: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Istilah penyusunnya — contoh uji satu koefisien — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam uji keberartian koefisien. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh uji satu koefisien diringkas oleh pakem cabang berikut: penduga tak bias, efisien, konsisten, dan cukup. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh uji satu koefisien pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh uji satu koefisien dari awal sampai akhir: rumusan soal, penerapan pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta pada contoh uji satu koefisien, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh uji satu koefisien yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh uji satu koefisien dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam uji keberartian koefisien. Ruang subbab sebelumnya ("Uji Wald koefisien logistik") dan subbab berikutnya ("Memeriksa nilai Wald") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Uji Wald koefisien logistik" sebagai bekal masuk; tanpa bekal itu, contoh uji satu koefisien kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa nilai Wald", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh uji satu koefisien sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa nilai Wald</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa nilai Wald secara tepat dalam rangkaian uji keberartian koefisien. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa nilai Wald dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa nilai Wald dalam uji keberartian koefisien</li>
    <li>Kerangka: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio; dimensi hitung terkait: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa nilai Wald dipahami mengikuti pakem cabang Statistika — data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Unsur istilah yang menyusunnya (memeriksa nilai Wald) diurai lebih dulu, sebab kekeliruan pada uji keberartian koefisien umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa nilai Wald bertumpu pada pakem cabang ini: statistik deskriptif lawan inferensial: generalisasi tak pasti. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa nilai Wald dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi uji keberartian koefisien diambil kasus yang memuat memeriksa nilai Wald, lalu memeriksa nilai Wald dikerjakan mengikuti pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa nilai Wald dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa nilai Wald harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini uji keberartian koefisien dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh uji satu koefisien") dan subbab berikutnya ("Menyimpulkan keberartian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh uji satu koefisien" sebagai bekal masuk; tanpa bekal itu, memeriksa nilai Wald kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan keberartian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan uji keberartian koefisien dengan pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan keberartian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan keberartian secara tepat dalam rangkaian uji keberartian koefisien. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan keberartian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan keberartian dalam uji keberartian koefisien</li>
    <li>Kerangka: metode momen lawan MLE maksimumkan L(theta) via log L; kerangka kerja terkait: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan keberartian dipahami mengikuti pakem cabang Statistika — metode momen lawan MLE maksimumkan L(theta) via log L. Istilah penyusunnya — menyimpulkan keberartian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam uji keberartian koefisien. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan keberartian bertumpu pada pakem cabang ini: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan keberartian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi uji keberartian koefisien diambil kasus yang memuat menyimpulkan keberartian, lalu menyimpulkan keberartian dikerjakan mengikuti pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan keberartian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan keberartian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam uji keberartian koefisien. Ruang subbab sebelumnya ("Memeriksa nilai Wald") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa nilai Wald" sebagai bekal masuk; tanpa bekal itu, menyimpulkan keberartian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan uji keberartian koefisien dengan pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan keberartian, kekeliruan khas pembaca adalah tertukar antara menyimpulkan keberartian dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian uji keberartian koefisien. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam uji keberartian koefisien</li>
    <li>Kerangka: penduga tak bias, efisien, konsisten, dan cukup; dimensi hitung terkait: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Statistika — data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam uji keberartian koefisien. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: bootstrap ambil ulang dengan pengembalian dan uji permutasi label. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi uji keberartian koefisien diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem statistik deskriptif lawan inferensial: generalisasi tak pasti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini uji keberartian koefisien dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan keberartian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan keberartian" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal uji keberartian koefisien untuk dipakai pada bab berikutnya, "Menilai kelayakan model logistik". Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan uji keberartian koefisien dengan pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Menilai kelayakan model logistik</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui ukuran kelayakan model logistik; Contoh penilaian kelayakan; Memeriksa kecocokan model; Menyimpulkan kelayakan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan menilai kelayakan model logistik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Ukuran kelayakan model logistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan ukuran kelayakan model logistik secara tepat dalam rangkaian menilai kelayakan model logistik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok ukuran kelayakan model logistik tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok ukuran kelayakan model logistik dalam menilai kelayakan model logistik</li>
    <li>Kerangka: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval; dimensi hitung terkait: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti ukuran kelayakan model logistik sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Unsur istilah yang menyusunnya (ukuran kelayakan model logistik) diurai lebih dulu, sebab kekeliruan pada menilai kelayakan model logistik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur ukuran kelayakan model logistik diringkas oleh pakem cabang berikut: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi ukuran kelayakan model logistik pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus ukuran kelayakan model logistik dari awal sampai akhir: rumusan soal, penerapan pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval pada ukuran kelayakan model logistik, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data ukuran kelayakan model logistik yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang ukuran kelayakan model logistik dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menilai kelayakan model logistik dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh penilaian kelayakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, ukuran kelayakan model logistik meletakkan bekal bagi seluruh rangkaian menilai kelayakan model logistik. Ke depan, hasilnya diteruskan ke "Contoh penilaian kelayakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil ukuran kelayakan model logistik sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Contoh penilaian kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh penilaian kelayakan secara tepat dalam rangkaian menilai kelayakan model logistik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh penilaian kelayakan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh penilaian kelayakan dalam menilai kelayakan model logistik</li>
    <li>Kerangka: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta; kerangka kerja terkait: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh penilaian kelayakan sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Pembaca dikenalkan pada kosakata pokoknya — contoh penilaian kelayakan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menilai kelayakan model logistik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh penilaian kelayakan diringkas oleh pakem cabang berikut: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh penilaian kelayakan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh penilaian kelayakan dari awal sampai akhir: rumusan soal, penerapan pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah pada contoh penilaian kelayakan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh penilaian kelayakan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh penilaian kelayakan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menilai kelayakan model logistik. Ruang subbab sebelumnya ("Ukuran kelayakan model logistik") dan subbab berikutnya ("Memeriksa kecocokan model") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Ukuran kelayakan model logistik" sebagai bekal masuk; tanpa bekal itu, contoh penilaian kelayakan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kecocokan model", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem penduga tak bias, efisien, konsisten, dan cukup; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh penilaian kelayakan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh penilaian kelayakan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam menilai kelayakan model logistik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa kecocokan model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kecocokan model secara tepat dalam rangkaian menilai kelayakan model logistik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kecocokan model tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kecocokan model dalam menilai kelayakan model logistik</li>
    <li>Kerangka: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah; dimensi hitung terkait: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kecocokan model dipahami mengikuti pakem cabang Statistika — khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Unsur istilah yang menyusunnya (memeriksa kecocokan model) diurai lebih dulu, sebab kekeliruan pada menilai kelayakan model logistik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kecocokan model bertumpu pada pakem cabang ini: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kecocokan model dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menilai kelayakan model logistik diambil kasus yang memuat memeriksa kecocokan model, lalu memeriksa kecocokan model dikerjakan mengikuti pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kecocokan model dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kecocokan model harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menilai kelayakan model logistik. Ruang subbab sebelumnya ("Contoh penilaian kelayakan") dan subbab berikutnya ("Menyimpulkan kelayakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh penilaian kelayakan" sebagai bekal masuk; tanpa bekal itu, memeriksa kecocokan model kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan kelayakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan menilai kelayakan model logistik dengan pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan kelayakan secara tepat dalam rangkaian menilai kelayakan model logistik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan kelayakan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan kelayakan dalam menilai kelayakan model logistik</li>
    <li>Kerangka: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey; kerangka kerja terkait: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan kelayakan dipahami mengikuti pakem cabang Statistika — khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Unsur istilah yang menyusunnya (menyimpulkan kelayakan) diurai lebih dulu, sebab kekeliruan pada menilai kelayakan model logistik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan kelayakan bertumpu pada pakem cabang ini: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan kelayakan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menilai kelayakan model logistik diambil kasus yang memuat menyimpulkan kelayakan, lalu menyimpulkan kelayakan dikerjakan mengikuti pakem statistik deskriptif lawan inferensial: generalisasi tak pasti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan kelayakan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan kelayakan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menilai kelayakan model logistik. Ruang subbab sebelumnya ("Memeriksa kecocokan model") dan subbab berikutnya ("Latihan menyusun model peluang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa kecocokan model" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kelayakan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun model peluang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan menilai kelayakan model logistik dengan pakem penduga tak bias, efisien, konsisten, dan cukup; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan kelayakan, kekeliruan khas pembaca adalah tertukar antara menyimpulkan kelayakan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun model peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun model peluang secara tepat dalam rangkaian menilai kelayakan model logistik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menyusun model peluang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun model peluang dalam menilai kelayakan model logistik</li>
    <li>Kerangka: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio; dimensi hitung terkait: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menyusun model peluang, dibaca persis dalam pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Istilah penyusunnya — latihan menyusun model peluang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menilai kelayakan model logistik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menyusun model peluang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menyusun model peluang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menilai kelayakan model logistik yang memuat latihan menyusun model peluang: diketahui dan ditanyakan ditulis lebih dulu, pakem statistik deskriptif lawan inferensial: generalisasi tak pasti diterapkan pada latihan menyusun model peluang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menyusun model peluang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menyusun model peluang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menilai kelayakan model logistik. Ruang subbab sebelumnya ("Menyimpulkan kelayakan") dan subbab berikutnya ("Memeriksa kelayakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan kelayakan" sebagai bekal masuk; tanpa bekal itu, latihan menyusun model peluang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kelayakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menyusun model peluang ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kelayakan secara tepat dalam rangkaian menilai kelayakan model logistik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kelayakan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kelayakan dalam menilai kelayakan model logistik</li>
    <li>Kerangka: bootstrap ambil ulang dengan pengembalian dan uji permutasi label; kerangka kerja terkait: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kelayakan, dibaca persis dalam pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kelayakan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menilai kelayakan model logistik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: penduga tak bias, efisien, konsisten, dan cukup. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kelayakan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kelayakan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menilai kelayakan model logistik yang memuat memeriksa kelayakan: diketahui dan ditanyakan ditulis lebih dulu, pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT diterapkan pada memeriksa kelayakan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kelayakan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kelayakan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menilai kelayakan model logistik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menyusun model peluang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun model peluang" sebagai bekal masuk; tanpa bekal itu, memeriksa kelayakan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal menilai kelayakan model logistik untuk dipakai pada bab berikutnya, "Ramalan peluang dengan model". Pada peta cabang Statistika, pokok ini bertumpu pada pakem statistik deskriptif lawan inferensial: generalisasi tak pasti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Ramalan peluang dengan model</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan ramalan peluang dengan model sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian ramalan peluang dengan model. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kasus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam ramalan peluang dengan model</li>
    <li>Kerangka: statistik deskriptif lawan inferensial: generalisasi tak pasti; dimensi hitung terkait: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Statistika — SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ramalan peluang dengan model. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ramalan peluang dengan model diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam ramalan peluang dengan model. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian ramalan peluang dengan model. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan ramalan peluang dengan model dengan pakem bootstrap ambil ulang dengan pengembalian dan uji permutasi label; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh kasus, kekeliruan khas pembaca adalah tertukar antara contoh kasus dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian ramalan peluang dengan model. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam ramalan peluang dengan model</li>
    <li>Kerangka: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku; kerangka kerja terkait: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ramalan peluang dengan model. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: penduga tak bias, efisien, konsisten, dan cukup. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ramalan peluang dengan model yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam ramalan peluang dengan model. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian ramalan peluang dengan model. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam ramalan peluang dengan model</li>
    <li>Kerangka: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar; dimensi hitung terkait: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Statistika — SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ramalan peluang dengan model. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ramalan peluang dengan model diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam ramalan peluang dengan model. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan ramalan peluang dengan model dengan pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan, kekeliruan khas pembaca adalah tertukar antara menyimpulkan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian ramalan peluang dengan model. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam ramalan peluang dengan model</li>
    <li>Kerangka: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT; kerangka kerja terkait: metode momen lawan MLE maksimumkan L(theta) via log L</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ramalan peluang dengan model. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: penduga tak bias, efisien, konsisten, dan cukup. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ramalan peluang dengan model yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam ramalan peluang dengan model. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kelayakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kelayakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kelayakan secara tepat dalam rangkaian ramalan peluang dengan model. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kelayakan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kelayakan dalam ramalan peluang dengan model</li>
    <li>Kerangka: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio; dimensi hitung terkait: metode momen lawan MLE maksimumkan L(theta) via log L</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kelayakan dipahami mengikuti pakem cabang Statistika — SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Unsur istilah yang menyusunnya (memeriksa kelayakan) diurai lebih dulu, sebab kekeliruan pada ramalan peluang dengan model umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kelayakan bertumpu pada pakem cabang ini: penduga tak bias, efisien, konsisten, dan cukup. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kelayakan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ramalan peluang dengan model diambil kasus yang memuat memeriksa kelayakan, lalu memeriksa kelayakan dikerjakan mengikuti pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kelayakan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kelayakan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam ramalan peluang dengan model. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kelayakan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal ramalan peluang dengan model untuk dipakai pada bab berikutnya, "Regresi Poisson untuk data cacah". Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan ramalan peluang dengan model dengan pakem statistik deskriptif lawan inferensial: generalisasi tak pasti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Regresi Poisson untuk data cacah</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan regresi Poisson untuk data cacah sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian regresi Poisson untuk data cacah. Pada akhir subbab, pembaca sanggup membedakan contoh kasus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam regresi Poisson untuk data cacah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam regresi Poisson untuk data cacah</li>
    <li>Kerangka: metode momen lawan MLE maksimumkan L(theta) via log L; dimensi hitung terkait: metode momen lawan MLE maksimumkan L(theta) via log L</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Statistika — data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam regresi Poisson untuk data cacah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi regresi Poisson untuk data cacah diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam regresi Poisson untuk data cacah. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian regresi Poisson untuk data cacah. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan regresi Poisson untuk data cacah dengan pakem bootstrap ambil ulang dengan pengembalian dan uji permutasi label; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian regresi Poisson untuk data cacah. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam regresi Poisson untuk data cacah</li>
    <li>Kerangka: penduga tak bias, efisien, konsisten, dan cukup; kerangka kerja terkait: penduga tak bias, efisien, konsisten, dan cukup</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Statistika: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di regresi Poisson untuk data cacah, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang regresi Poisson untuk data cacah yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem penduga tak bias, efisien, konsisten, dan cukup diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam regresi Poisson untuk data cacah. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian regresi Poisson untuk data cacah. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam regresi Poisson untuk data cacah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam regresi Poisson untuk data cacah</li>
    <li>Kerangka: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval; dimensi hitung terkait: penduga tak bias, efisien, konsisten, dan cukup</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Statistika — EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada regresi Poisson untuk data cacah umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi regresi Poisson untuk data cacah diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem statistik deskriptif lawan inferensial: generalisasi tak pasti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam regresi Poisson untuk data cacah. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan regresi Poisson untuk data cacah dengan pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian regresi Poisson untuk data cacah. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam regresi Poisson untuk data cacah</li>
    <li>Kerangka: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta; kerangka kerja terkait: penduga tak bias, efisien, konsisten, dan cukup</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Statistika: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di regresi Poisson untuk data cacah, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang regresi Poisson untuk data cacah yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem bootstrap ambil ulang dengan pengembalian dan uji permutasi label diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini regresi Poisson untuk data cacah dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menyusun model peluang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun model peluang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun model peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun model peluang secara tepat dalam rangkaian regresi Poisson untuk data cacah. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menyusun model peluang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun model peluang dalam regresi Poisson untuk data cacah</li>
    <li>Kerangka: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah; dimensi hitung terkait: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menyusun model peluang, dibaca persis dalam pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Pembaca dikenalkan pada kosakata pokoknya — latihan menyusun model peluang — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di regresi Poisson untuk data cacah, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menyusun model peluang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menyusun model peluang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang regresi Poisson untuk data cacah yang memuat latihan menyusun model peluang: diketahui dan ditanyakan ditulis lebih dulu, pakem EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar diterapkan pada latihan menyusun model peluang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menyusun model peluang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menyusun model peluang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam regresi Poisson untuk data cacah. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menyusun model peluang kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal regresi Poisson untuk data cacah untuk dipakai pada bab berikutnya, "Model log-linear untuk tabel". Pada peta cabang Statistika, pokok ini bertumpu pada pakem metode momen lawan MLE maksimumkan L(theta) via log L dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menyusun model peluang ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data miring ke median-IQR, data simetris ke rata-rata-simpangan baku); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Model log-linear untuk tabel</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model log-linear untuk tabel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian model log-linear untuk tabel. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kasus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam model log-linear untuk tabel</li>
    <li>Kerangka: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey; dimensi hitung terkait: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Statistika: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada model log-linear untuk tabel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model log-linear untuk tabel. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian model log-linear untuk tabel. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem data miring ke median-IQR, data simetris ke rata-rata-simpangan baku; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh kasus rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model log-linear untuk tabel. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian model log-linear untuk tabel. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam model log-linear untuk tabel</li>
    <li>Kerangka: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio; kerangka kerja terkait: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model log-linear untuk tabel, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model log-linear untuk tabel yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem bootstrap ambil ulang dengan pengembalian dan uji permutasi label diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model log-linear untuk tabel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem penduga tak bias, efisien, konsisten, dan cukup dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian model log-linear untuk tabel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam model log-linear untuk tabel</li>
    <li>Kerangka: bootstrap ambil ulang dengan pengembalian dan uji permutasi label; dimensi hitung terkait: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Statistika — penduga tak bias, efisien, konsisten, dan cukup. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model log-linear untuk tabel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model log-linear untuk tabel diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem statistik deskriptif lawan inferensial: generalisasi tak pasti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model log-linear untuk tabel. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan model log-linear untuk tabel dengan pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan, kekeliruan khas pembaca adalah tertukar antara menyimpulkan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian model log-linear untuk tabel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam model log-linear untuk tabel</li>
    <li>Kerangka: statistik deskriptif lawan inferensial: generalisasi tak pasti; kerangka kerja terkait: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Statistika — SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model log-linear untuk tabel, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model log-linear untuk tabel diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model log-linear untuk tabel. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menyusun model peluang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun model peluang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan model log-linear untuk tabel dengan pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun model peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun model peluang secara tepat dalam rangkaian model log-linear untuk tabel. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menyusun model peluang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun model peluang dalam model log-linear untuk tabel</li>
    <li>Kerangka: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku; dimensi hitung terkait: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menyusun model peluang sebagaimana dirumuskan pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Istilah penyusunnya — latihan menyusun model peluang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model log-linear untuk tabel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menyusun model peluang diringkas oleh pakem cabang berikut: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menyusun model peluang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menyusun model peluang dari awal sampai akhir: rumusan soal, penerapan pakem bootstrap ambil ulang dengan pengembalian dan uji permutasi label pada latihan menyusun model peluang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menyusun model peluang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menyusun model peluang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model log-linear untuk tabel. Ruang subbab sebelumnya ("Mencatat hasil") dan subbab berikutnya ("Memeriksa kelayakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menyusun model peluang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kelayakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem penduga tak bias, efisien, konsisten, dan cukup; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menyusun model peluang sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menyusun model peluang rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model log-linear untuk tabel. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kelayakan secara tepat dalam rangkaian model log-linear untuk tabel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kelayakan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kelayakan dalam model log-linear untuk tabel</li>
    <li>Kerangka: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar; kerangka kerja terkait: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kelayakan, dibaca persis dalam pakem cabang Statistika: bootstrap ambil ulang dengan pengembalian dan uji permutasi label. Unsur istilah yang menyusunnya (memeriksa kelayakan) diurai lebih dulu, sebab kekeliruan pada model log-linear untuk tabel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kelayakan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kelayakan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model log-linear untuk tabel yang memuat memeriksa kelayakan: diketahui dan ditanyakan ditulis lebih dulu, pakem metode momen lawan MLE maksimumkan L(theta) via log L diterapkan pada memeriksa kelayakan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kelayakan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kelayakan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model log-linear untuk tabel. Ruang subbab sebelumnya ("Latihan menyusun model peluang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun model peluang" sebagai bekal masuk; tanpa bekal itu, memeriksa kelayakan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model log-linear untuk tabel untuk dipakai pada bab berikutnya, "Gagasan model linier terumumkan". Pada peta cabang Statistika, pokok ini bertumpu pada pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa kelayakan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Gagasan model linier terumumkan</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gagasan model linier terumumkan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian gagasan model linier terumumkan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kasus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam gagasan model linier terumumkan</li>
    <li>Kerangka: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT; dimensi hitung terkait: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Statistika: penduga tak bias, efisien, konsisten, dan cukup. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gagasan model linier terumumkan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: statistik deskriptif lawan inferensial: generalisasi tak pasti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan model linier terumumkan. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian gagasan model linier terumumkan. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian gagasan model linier terumumkan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam gagasan model linier terumumkan</li>
    <li>Kerangka: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio; kerangka kerja terkait: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada gagasan model linier terumumkan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan model linier terumumkan. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gagasan model linier terumumkan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian gagasan model linier terumumkan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam gagasan model linier terumumkan</li>
    <li>Kerangka: metode momen lawan MLE maksimumkan L(theta) via log L; dimensi hitung terkait: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Statistika: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada gagasan model linier terumumkan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: statistik deskriptif lawan inferensial: generalisasi tak pasti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem metode momen lawan MLE maksimumkan L(theta) via log L pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan model linier terumumkan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian gagasan model linier terumumkan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam gagasan model linier terumumkan</li>
    <li>Kerangka: penduga tak bias, efisien, konsisten, dan cukup; kerangka kerja terkait: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Statistika — bootstrap ambil ulang dengan pengembalian dan uji permutasi label. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gagasan model linier terumumkan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan model linier terumumkan diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem data miring ke median-IQR, data simetris ke rata-rata-simpangan baku sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan model linier terumumkan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kelayakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kelayakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan gagasan model linier terumumkan dengan pakem penduga tak bias, efisien, konsisten, dan cukup; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat hasil, kekeliruan khas pembaca adalah tertukar antara mencatat hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kelayakan secara tepat dalam rangkaian gagasan model linier terumumkan. Pada akhir subbab, pembaca sanggup membedakan memeriksa kelayakan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan model linier terumumkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kelayakan dalam gagasan model linier terumumkan</li>
    <li>Kerangka: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval; dimensi hitung terkait: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kelayakan, dibaca persis dalam pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kelayakan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gagasan model linier terumumkan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: statistik deskriptif lawan inferensial: generalisasi tak pasti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kelayakan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kelayakan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan model linier terumumkan yang memuat memeriksa kelayakan: diketahui dan ditanyakan ditulis lebih dulu, pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey diterapkan pada memeriksa kelayakan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kelayakan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kelayakan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan model linier terumumkan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kelayakan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gagasan model linier terumumkan untuk dipakai pada bab berikutnya, "Kesalahan umum regresi logistik". Pada peta cabang Statistika, pokok ini bertumpu pada pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum regresi logistik</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui menafsirkan koefisien sebagai perubahan peluang; Mengabaikan kolinearitas; Memakai R-kuadrat biasa; Cara memperbaiki. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kesalahan umum regresi logistik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Menafsirkan koefisien sebagai perubahan peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menafsirkan koefisien sebagai perubahan peluang secara tepat dalam rangkaian kesalahan umum regresi logistik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menafsirkan koefisien sebagai perubahan peluang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menafsirkan koefisien sebagai perubahan peluang dalam kesalahan umum regresi logistik</li>
    <li>Kerangka: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta; dimensi hitung terkait: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menafsirkan koefisien sebagai perubahan peluang sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Pembaca dikenalkan pada kosakata pokoknya — menafsirkan koefisien sebagai perubahan peluang — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum regresi logistik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menafsirkan koefisien sebagai perubahan peluang diringkas oleh pakem cabang berikut: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menafsirkan koefisien sebagai perubahan peluang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menafsirkan koefisien sebagai perubahan peluang dari awal sampai akhir: rumusan soal, penerapan pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT pada menafsirkan koefisien sebagai perubahan peluang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menafsirkan koefisien sebagai perubahan peluang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menafsirkan koefisien sebagai perubahan peluang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum regresi logistik. Ruang subbab berikutnya ("Mengabaikan kolinearitas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, menafsirkan koefisien sebagai perubahan peluang meletakkan bekal bagi seluruh rangkaian kesalahan umum regresi logistik. Ke depan, hasilnya diteruskan ke "Mengabaikan kolinearitas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menafsirkan koefisien sebagai perubahan peluang sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menafsirkan koefisien sebagai perubahan peluang rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kesalahan umum regresi logistik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mengabaikan kolinearitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengabaikan kolinearitas secara tepat dalam rangkaian kesalahan umum regresi logistik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mengabaikan kolinearitas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mengabaikan kolinearitas dalam kesalahan umum regresi logistik</li>
    <li>Kerangka: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah; kerangka kerja terkait: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mengabaikan kolinearitas dipahami mengikuti pakem cabang Statistika — khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Pembaca dikenalkan pada kosakata pokoknya — mengabaikan kolinearitas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum regresi logistik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mengabaikan kolinearitas bertumpu pada pakem cabang ini: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mengabaikan kolinearitas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum regresi logistik diambil kasus yang memuat mengabaikan kolinearitas, lalu mengabaikan kolinearitas dikerjakan mengikuti pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mengabaikan kolinearitas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mengabaikan kolinearitas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum regresi logistik. Ruang subbab sebelumnya ("Menafsirkan koefisien sebagai perubahan peluang") dan subbab berikutnya ("Memakai R-kuadrat biasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menafsirkan koefisien sebagai perubahan peluang" sebagai bekal masuk; tanpa bekal itu, mengabaikan kolinearitas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memakai R-kuadrat biasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan kesalahan umum regresi logistik dengan pakem EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Memakai R-kuadrat biasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memakai R-kuadrat biasa secara tepat dalam rangkaian kesalahan umum regresi logistik. Pada akhir subbab, pembaca sanggup membedakan memakai R-kuadrat biasa dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan umum regresi logistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memakai R-kuadrat biasa dalam kesalahan umum regresi logistik</li>
    <li>Kerangka: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey; dimensi hitung terkait: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memakai R-kuadrat biasa, dibaca persis dalam pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Pembaca dikenalkan pada kosakata pokoknya — memakai R-kuadrat biasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum regresi logistik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memakai R-kuadrat biasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memakai R-kuadrat biasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum regresi logistik yang memuat memakai R-kuadrat biasa: diketahui dan ditanyakan ditulis lebih dulu, pakem metode momen lawan MLE maksimumkan L(theta) via log L diterapkan pada memakai R-kuadrat biasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memakai R-kuadrat biasa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memakai R-kuadrat biasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum regresi logistik. Ruang subbab sebelumnya ("Mengabaikan kolinearitas") dan subbab berikutnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mengabaikan kolinearitas" sebagai bekal masuk; tanpa bekal itu, memakai R-kuadrat biasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Cara memperbaiki", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem bootstrap ambil ulang dengan pengembalian dan uji permutasi label dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memakai R-kuadrat biasa ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tipe I alarm palsu, tipe II, dan kuasa 1-beta); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara memperbaiki secara tepat dalam rangkaian kesalahan umum regresi logistik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cara memperbaiki — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok cara memperbaiki dalam kesalahan umum regresi logistik</li>
    <li>Kerangka: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio; kerangka kerja terkait: bootstrap ambil ulang dengan pengembalian dan uji permutasi label</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cara memperbaiki sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Istilah penyusunnya — cara memperbaiki — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum regresi logistik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cara memperbaiki diringkas oleh pakem cabang berikut: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cara memperbaiki pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cara memperbaiki dari awal sampai akhir: rumusan soal, penerapan pakem EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar pada cara memperbaiki, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cara memperbaiki yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cara memperbaiki dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum regresi logistik. Ruang subbab sebelumnya ("Memakai R-kuadrat biasa") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memakai R-kuadrat biasa" sebagai bekal masuk; tanpa bekal itu, cara memperbaiki kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem statistik deskriptif lawan inferensial: generalisasi tak pasti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cara memperbaiki sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian kesalahan umum regresi logistik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam kesalahan umum regresi logistik</li>
    <li>Kerangka: bootstrap ambil ulang dengan pengembalian dan uji permutasi label; dimensi hitung terkait: bootstrap ambil ulang dengan pengembalian dan uji permutasi label</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum regresi logistik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: penduga tak bias, efisien, konsisten, dan cukup. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum regresi logistik yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem bootstrap ambil ulang dengan pengembalian dan uji permutasi label diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum regresi logistik. Ruang subbab sebelumnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Cara memperbaiki" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kesalahan umum regresi logistik untuk dipakai pada bab berikutnya, "Latihan odds dan logit". Pada peta cabang Statistika, pokok ini bertumpu pada pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan odds dan logit</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui soal dua kategori; Soal satu peubah penjelas; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan odds dan logit sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal dua kategori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal dua kategori secara tepat dalam rangkaian latihan odds dan logit. Pada akhir subbab, pembaca sanggup membedakan soal dua kategori dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan odds dan logit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal dua kategori dalam latihan odds dan logit</li>
    <li>Kerangka: statistik deskriptif lawan inferensial: generalisasi tak pasti; dimensi hitung terkait: bootstrap ambil ulang dengan pengembalian dan uji permutasi label</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti soal dua kategori sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Istilah penyusunnya — soal dua kategori — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan odds dan logit. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur soal dua kategori diringkas oleh pakem cabang berikut: penduga tak bias, efisien, konsisten, dan cukup. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi soal dua kategori pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus soal dua kategori dari awal sampai akhir: rumusan soal, penerapan pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval pada soal dua kategori, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data soal dua kategori yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang soal dua kategori dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan odds dan logit. Ruang subbab berikutnya ("Soal satu peubah penjelas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal dua kategori meletakkan bekal bagi seluruh rangkaian latihan odds dan logit. Ke depan, hasilnya diteruskan ke "Soal satu peubah penjelas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil soal dua kategori sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Soal satu peubah penjelas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal satu peubah penjelas secara tepat dalam rangkaian latihan odds dan logit. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal satu peubah penjelas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal satu peubah penjelas dalam latihan odds dan logit</li>
    <li>Kerangka: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku; kerangka kerja terkait: statistik deskriptif lawan inferensial: generalisasi tak pasti</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal satu peubah penjelas, dibaca persis dalam pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Unsur istilah yang menyusunnya (soal satu peubah penjelas) diurai lebih dulu, sebab kekeliruan pada latihan odds dan logit umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal satu peubah penjelas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal satu peubah penjelas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan odds dan logit yang memuat soal satu peubah penjelas: diketahui dan ditanyakan ditulis lebih dulu, pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval diterapkan pada soal satu peubah penjelas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal satu peubah penjelas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal satu peubah penjelas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan odds dan logit. Ruang subbab sebelumnya ("Soal dua kategori") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal dua kategori" sebagai bekal masuk; tanpa bekal itu, soal satu peubah penjelas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan odds dan logit. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal campuran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan odds dan logit</li>
    <li>Kerangka: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar; dimensi hitung terkait: statistik deskriptif lawan inferensial: generalisasi tak pasti</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal campuran, dibaca persis dalam pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Istilah penyusunnya — soal campuran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan odds dan logit. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal campuran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal campuran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan odds dan logit yang memuat soal campuran: diketahui dan ditanyakan ditulis lebih dulu, pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey diterapkan pada soal campuran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal campuran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal campuran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan odds dan logit. Ruang subbab sebelumnya ("Soal satu peubah penjelas") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal satu peubah penjelas" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada soal campuran ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan odds dan logit. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pembahasan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan odds dan logit</li>
    <li>Kerangka: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT; kerangka kerja terkait: statistik deskriptif lawan inferensial: generalisasi tak pasti</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pembahasan dipahami mengikuti pakem cabang Statistika — khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Istilah penyusunnya — pembahasan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan odds dan logit. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pembahasan bertumpu pada pakem cabang ini: metode momen lawan MLE maksimumkan L(theta) via log L. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pembahasan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan odds dan logit diambil kasus yang memuat pembahasan, lalu pembahasan dikerjakan mengikuti pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pembahasan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pembahasan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan odds dan logit. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Latihan menyusun model peluang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun model peluang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan latihan odds dan logit dengan pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun model peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun model peluang secara tepat dalam rangkaian latihan odds dan logit. Pada akhir subbab, pembaca sanggup membedakan latihan menyusun model peluang dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan odds dan logit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun model peluang dalam latihan odds dan logit</li>
    <li>Kerangka: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio; dimensi hitung terkait: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menyusun model peluang sebagaimana dirumuskan pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Unsur istilah yang menyusunnya (latihan menyusun model peluang) diurai lebih dulu, sebab kekeliruan pada latihan odds dan logit umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menyusun model peluang diringkas oleh pakem cabang berikut: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menyusun model peluang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menyusun model peluang dari awal sampai akhir: rumusan soal, penerapan pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta pada latihan menyusun model peluang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menyusun model peluang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menyusun model peluang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan odds dan logit dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pembahasan") dan subbab berikutnya ("Memeriksa kelayakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, latihan menyusun model peluang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kelayakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem penduga tak bias, efisien, konsisten, dan cukup; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menyusun model peluang sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menyusun model peluang rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan odds dan logit. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kelayakan secara tepat dalam rangkaian latihan odds dan logit. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kelayakan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kelayakan dalam latihan odds dan logit</li>
    <li>Kerangka: metode momen lawan MLE maksimumkan L(theta) via log L; kerangka kerja terkait: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kelayakan, dibaca persis dalam pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Unsur istilah yang menyusunnya (memeriksa kelayakan) diurai lebih dulu, sebab kekeliruan pada latihan odds dan logit umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kelayakan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kelayakan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan odds dan logit yang memuat memeriksa kelayakan: diketahui dan ditanyakan ditulis lebih dulu, pakem metode momen lawan MLE maksimumkan L(theta) via log L diterapkan pada memeriksa kelayakan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kelayakan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kelayakan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan odds dan logit. Ruang subbab sebelumnya ("Latihan menyusun model peluang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun model peluang" sebagai bekal masuk; tanpa bekal itu, memeriksa kelayakan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan odds dan logit untuk dipakai pada bab berikutnya, "Latihan tafsiran rasio odds". Pada peta cabang Statistika, pokok ini bertumpu pada pakem bootstrap ambil ulang dengan pengembalian dan uji permutasi label dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa kelayakan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan tafsiran rasio odds</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui soal sederhana; Soal dua peubah; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan tafsiran rasio odds sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal sederhana secara tepat dalam rangkaian latihan tafsiran rasio odds. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal sederhana — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal sederhana dalam latihan tafsiran rasio odds</li>
    <li>Kerangka: penduga tak bias, efisien, konsisten, dan cukup; dimensi hitung terkait: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti soal sederhana sebagaimana dirumuskan pakem cabang Statistika: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Istilah penyusunnya — soal sederhana — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan tafsiran rasio odds. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur soal sederhana diringkas oleh pakem cabang berikut: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi soal sederhana pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus soal sederhana dari awal sampai akhir: rumusan soal, penerapan pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey pada soal sederhana, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data soal sederhana yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang soal sederhana dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan tafsiran rasio odds. Ruang subbab berikutnya ("Soal dua peubah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal sederhana meletakkan bekal bagi seluruh rangkaian latihan tafsiran rasio odds. Ke depan, hasilnya diteruskan ke "Soal dua peubah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem statistik deskriptif lawan inferensial: generalisasi tak pasti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil soal sederhana sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Soal dua peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal dua peubah secara tepat dalam rangkaian latihan tafsiran rasio odds. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok soal dua peubah tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal dua peubah dalam latihan tafsiran rasio odds</li>
    <li>Kerangka: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval; kerangka kerja terkait: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal dua peubah, dibaca persis dalam pakem cabang Statistika: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Pembaca dikenalkan pada kosakata pokoknya — soal dua peubah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan tafsiran rasio odds, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal dua peubah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal dua peubah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan tafsiran rasio odds yang memuat soal dua peubah: diketahui dan ditanyakan ditulis lebih dulu, pakem penduga tak bias, efisien, konsisten, dan cukup diterapkan pada soal dua peubah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal dua peubah diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal dua peubah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan tafsiran rasio odds. Ruang subbab sebelumnya ("Soal sederhana") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal sederhana" sebagai bekal masuk; tanpa bekal itu, soal dua peubah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan tafsiran rasio odds. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal campuran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan tafsiran rasio odds</li>
    <li>Kerangka: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta; dimensi hitung terkait: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal campuran dipahami mengikuti pakem cabang Statistika — khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Pembaca dikenalkan pada kosakata pokoknya — soal campuran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan tafsiran rasio odds, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal campuran bertumpu pada pakem cabang ini: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal campuran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan tafsiran rasio odds diambil kasus yang memuat soal campuran, lalu soal campuran dikerjakan mengikuti pakem penduga tak bias, efisien, konsisten, dan cukup sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal campuran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal campuran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan tafsiran rasio odds. Ruang subbab sebelumnya ("Soal dua peubah") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal dua peubah" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan latihan tafsiran rasio odds dengan pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada soal campuran, kekeliruan khas pembaca adalah tertukar antara soal campuran dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan tafsiran rasio odds. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pembahasan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan tafsiran rasio odds</li>
    <li>Kerangka: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah; kerangka kerja terkait: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pembahasan dipahami mengikuti pakem cabang Statistika — sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Istilah penyusunnya — pembahasan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan tafsiran rasio odds. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pembahasan bertumpu pada pakem cabang ini: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pembahasan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan tafsiran rasio odds diambil kasus yang memuat pembahasan, lalu pembahasan dikerjakan mengikuti pakem statistik deskriptif lawan inferensial: generalisasi tak pasti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pembahasan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pembahasan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan tafsiran rasio odds dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Memeriksa kelayakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kelayakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan latihan tafsiran rasio odds dengan pakem bootstrap ambil ulang dengan pengembalian dan uji permutasi label; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kelayakan secara tepat dalam rangkaian latihan tafsiran rasio odds. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kelayakan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kelayakan dalam latihan tafsiran rasio odds</li>
    <li>Kerangka: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey; dimensi hitung terkait: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kelayakan, dibaca persis dalam pakem cabang Statistika: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Unsur istilah yang menyusunnya (memeriksa kelayakan) diurai lebih dulu, sebab kekeliruan pada latihan tafsiran rasio odds umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kelayakan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kelayakan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan tafsiran rasio odds yang memuat memeriksa kelayakan: diketahui dan ditanyakan ditulis lebih dulu, pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval diterapkan pada memeriksa kelayakan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kelayakan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kelayakan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan tafsiran rasio odds. Ruang subbab sebelumnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, memeriksa kelayakan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan tafsiran rasio odds untuk dipakai pada bab berikutnya, "Soal cerita model kelulusan siswa". Pada peta cabang Statistika, pokok ini bertumpu pada pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita model kelulusan siswa</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui membaca data kelulusan; Menyusun model logistik kelulusan; Menafsirkan rasio odds kelulusan; Menyimpulkan peluang lulus. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan soal cerita model kelulusan siswa sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data kelulusan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca data kelulusan secara tepat dalam rangkaian soal cerita model kelulusan siswa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok membaca data kelulusan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data kelulusan dalam soal cerita model kelulusan siswa</li>
    <li>Kerangka: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio; dimensi hitung terkait: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah membaca data kelulusan, dibaca persis dalam pakem cabang Statistika: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar. Istilah penyusunnya — membaca data kelulusan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita model kelulusan siswa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks membaca data kelulusan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada membaca data kelulusan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita model kelulusan siswa yang memuat membaca data kelulusan: diketahui dan ditanyakan ditulis lebih dulu, pakem statistik deskriptif lawan inferensial: generalisasi tak pasti diterapkan pada membaca data kelulusan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada membaca data kelulusan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada membaca data kelulusan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita model kelulusan siswa. Ruang subbab berikutnya ("Menyusun model logistik kelulusan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca data kelulusan meletakkan bekal bagi seluruh rangkaian soal cerita model kelulusan siswa. Ke depan, hasilnya diteruskan ke "Menyusun model logistik kelulusan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem metode momen lawan MLE maksimumkan L(theta) via log L dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun model logistik kelulusan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun model logistik kelulusan secara tepat dalam rangkaian soal cerita model kelulusan siswa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyusun model logistik kelulusan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun model logistik kelulusan dalam soal cerita model kelulusan siswa</li>
    <li>Kerangka: bootstrap ambil ulang dengan pengembalian dan uji permutasi label; kerangka kerja terkait: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyusun model logistik kelulusan sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Istilah penyusunnya — menyusun model logistik kelulusan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita model kelulusan siswa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyusun model logistik kelulusan diringkas oleh pakem cabang berikut: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyusun model logistik kelulusan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyusun model logistik kelulusan dari awal sampai akhir: rumusan soal, penerapan pakem data miring ke median-IQR, data simetris ke rata-rata-simpangan baku pada menyusun model logistik kelulusan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyusun model logistik kelulusan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyusun model logistik kelulusan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita model kelulusan siswa. Ruang subbab sebelumnya ("Membaca data kelulusan") dan subbab berikutnya ("Menafsirkan rasio odds kelulusan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca data kelulusan" sebagai bekal masuk; tanpa bekal itu, menyusun model logistik kelulusan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menafsirkan rasio odds kelulusan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem bootstrap ambil ulang dengan pengembalian dan uji permutasi label; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyusun model logistik kelulusan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyusun model logistik kelulusan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam soal cerita model kelulusan siswa. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Menafsirkan rasio odds kelulusan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menafsirkan rasio odds kelulusan secara tepat dalam rangkaian soal cerita model kelulusan siswa. Pada akhir subbab, pembaca sanggup membedakan menafsirkan rasio odds kelulusan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita model kelulusan siswa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menafsirkan rasio odds kelulusan dalam soal cerita model kelulusan siswa</li>
    <li>Kerangka: statistik deskriptif lawan inferensial: generalisasi tak pasti; dimensi hitung terkait: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menafsirkan rasio odds kelulusan, dibaca persis dalam pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Pembaca dikenalkan pada kosakata pokoknya — menafsirkan rasio odds kelulusan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita model kelulusan siswa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menafsirkan rasio odds kelulusan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menafsirkan rasio odds kelulusan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita model kelulusan siswa yang memuat menafsirkan rasio odds kelulusan: diketahui dan ditanyakan ditulis lebih dulu, pakem statistik deskriptif lawan inferensial: generalisasi tak pasti diterapkan pada menafsirkan rasio odds kelulusan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menafsirkan rasio odds kelulusan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menafsirkan rasio odds kelulusan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini soal cerita model kelulusan siswa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyusun model logistik kelulusan") dan subbab berikutnya ("Menyimpulkan peluang lulus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun model logistik kelulusan" sebagai bekal masuk; tanpa bekal itu, menafsirkan rasio odds kelulusan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan peluang lulus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menafsirkan rasio odds kelulusan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan peluang lulus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan peluang lulus secara tepat dalam rangkaian soal cerita model kelulusan siswa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan peluang lulus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan peluang lulus dalam soal cerita model kelulusan siswa</li>
    <li>Kerangka: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku; kerangka kerja terkait: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan peluang lulus, dibaca persis dalam pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Istilah penyusunnya — menyimpulkan peluang lulus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita model kelulusan siswa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan peluang lulus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan peluang lulus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita model kelulusan siswa yang memuat menyimpulkan peluang lulus: diketahui dan ditanyakan ditulis lebih dulu, pakem data miring ke median-IQR, data simetris ke rata-rata-simpangan baku diterapkan pada menyimpulkan peluang lulus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan peluang lulus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan peluang lulus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita model kelulusan siswa. Ruang subbab sebelumnya ("Menafsirkan rasio odds kelulusan") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menafsirkan rasio odds kelulusan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan peluang lulus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan peluang lulus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian soal cerita model kelulusan siswa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam soal cerita model kelulusan siswa</li>
    <li>Kerangka: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar; dimensi hitung terkait: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Statistika: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada soal cerita model kelulusan siswa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini soal cerita model kelulusan siswa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan peluang lulus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan peluang lulus" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal soal cerita model kelulusan siswa untuk dipakai pada bab berikutnya, "Menaksir peluang kejadian". Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir peluang kejadian</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui contoh pembanding; Memeriksa kewajaran; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan menaksir peluang kejadian sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pembanding secara tepat dalam rangkaian menaksir peluang kejadian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh pembanding — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pembanding dalam menaksir peluang kejadian</li>
    <li>Kerangka: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT; dimensi hitung terkait: metode momen lawan MLE maksimumkan L(theta) via log L</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh pembanding, dibaca persis dalam pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Unsur istilah yang menyusunnya (contoh pembanding) diurai lebih dulu, sebab kekeliruan pada menaksir peluang kejadian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh pembanding.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh pembanding, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir peluang kejadian yang memuat contoh pembanding: diketahui dan ditanyakan ditulis lebih dulu, pakem bootstrap ambil ulang dengan pengembalian dan uji permutasi label diterapkan pada contoh pembanding baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh pembanding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh pembanding, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir peluang kejadian. Ruang subbab berikutnya ("Memeriksa kewajaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh pembanding meletakkan bekal bagi seluruh rangkaian menaksir peluang kejadian. Ke depan, hasilnya diteruskan ke "Memeriksa kewajaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kewajaran secara tepat dalam rangkaian menaksir peluang kejadian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kewajaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kewajaran dalam menaksir peluang kejadian</li>
    <li>Kerangka: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio; kerangka kerja terkait: metode momen lawan MLE maksimumkan L(theta) via log L</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kewajaran sebagaimana dirumuskan pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Unsur istilah yang menyusunnya (memeriksa kewajaran) diurai lebih dulu, sebab kekeliruan pada menaksir peluang kejadian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kewajaran diringkas oleh pakem cabang berikut: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kewajaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kewajaran dari awal sampai akhir: rumusan soal, penerapan pakem galat tipe I alarm palsu, tipe II, dan kuasa 1-beta pada memeriksa kewajaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kewajaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kewajaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir peluang kejadian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh pembanding") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pembanding" sebagai bekal masuk; tanpa bekal itu, memeriksa kewajaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kewajaran sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian menaksir peluang kejadian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam menaksir peluang kejadian</li>
    <li>Kerangka: metode momen lawan MLE maksimumkan L(theta) via log L; dimensi hitung terkait: metode momen lawan MLE maksimumkan L(theta) via log L</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir peluang kejadian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: metode momen lawan MLE maksimumkan L(theta) via log L. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir peluang kejadian yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir peluang kejadian. Ruang subbab sebelumnya ("Memeriksa kewajaran") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa kewajaran" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem penduga tak bias, efisien, konsisten, dan cukup dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian menaksir peluang kejadian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam menaksir peluang kejadian</li>
    <li>Kerangka: penduga tak bias, efisien, konsisten, dan cukup; kerangka kerja terkait: penduga tak bias, efisien, konsisten, dan cukup</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Statistika — SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menaksir peluang kejadian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: statistik deskriptif lawan inferensial: generalisasi tak pasti. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir peluang kejadian diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir peluang kejadian. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menyusun model peluang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun model peluang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan menaksir peluang kejadian dengan pakem khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun model peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun model peluang secara tepat dalam rangkaian menaksir peluang kejadian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menyusun model peluang dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun model peluang dalam menaksir peluang kejadian</li>
    <li>Kerangka: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval; dimensi hitung terkait: penduga tak bias, efisien, konsisten, dan cukup</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menyusun model peluang, dibaca persis dalam pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Istilah penyusunnya — latihan menyusun model peluang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menaksir peluang kejadian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: statistik deskriptif lawan inferensial: generalisasi tak pasti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menyusun model peluang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menyusun model peluang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir peluang kejadian yang memuat latihan menyusun model peluang: diketahui dan ditanyakan ditulis lebih dulu, pakem metode momen lawan MLE maksimumkan L(theta) via log L diterapkan pada latihan menyusun model peluang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menyusun model peluang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menyusun model peluang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir peluang kejadian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") dan subbab berikutnya ("Memeriksa kelayakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menyusun model peluang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kelayakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menyusun model peluang ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (statistik deskriptif lawan inferensial: generalisasi tak pasti); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kelayakan secara tepat dalam rangkaian menaksir peluang kejadian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kelayakan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kelayakan dalam menaksir peluang kejadian</li>
    <li>Kerangka: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta; kerangka kerja terkait: penduga tak bias, efisien, konsisten, dan cukup</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kelayakan, dibaca persis dalam pakem cabang Statistika: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kelayakan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir peluang kejadian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kelayakan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kelayakan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir peluang kejadian yang memuat memeriksa kelayakan: diketahui dan ditanyakan ditulis lebih dulu, pakem data miring ke median-IQR, data simetris ke rata-rata-simpangan baku diterapkan pada memeriksa kelayakan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kelayakan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kelayakan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir peluang kejadian. Ruang subbab sebelumnya ("Latihan menyusun model peluang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun model peluang" sebagai bekal masuk; tanpa bekal itu, memeriksa kelayakan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal menaksir peluang kejadian untuk dipakai pada bab berikutnya, "Tabel koefisien dan rasio odds". Pada peta cabang Statistika, pokok ini bertumpu pada pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Tabel koefisien dan rasio odds</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui kolom peubah; Kolom koefisien; Contoh pengisian; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tabel koefisien dan rasio odds sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kolom peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom peubah secara tepat dalam rangkaian tabel koefisien dan rasio odds. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kolom peubah dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom peubah dalam tabel koefisien dan rasio odds</li>
    <li>Kerangka: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah; dimensi hitung terkait: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kolom peubah, dibaca persis dalam pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Pembaca dikenalkan pada kosakata pokoknya — kolom peubah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel koefisien dan rasio odds, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kolom peubah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kolom peubah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel koefisien dan rasio odds yang memuat kolom peubah: diketahui dan ditanyakan ditulis lebih dulu, pakem data miring ke median-IQR, data simetris ke rata-rata-simpangan baku diterapkan pada kolom peubah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kolom peubah diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kolom peubah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tabel koefisien dan rasio odds. Ruang subbab berikutnya ("Kolom koefisien") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kolom peubah meletakkan bekal bagi seluruh rangkaian tabel koefisien dan rasio odds. Ke depan, hasilnya diteruskan ke "Kolom koefisien", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem bootstrap ambil ulang dengan pengembalian dan uji permutasi label dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kolom peubah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Kolom koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom koefisien secara tepat dalam rangkaian tabel koefisien dan rasio odds. Pada akhir subbab, pembaca sanggup membedakan kolom koefisien dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel koefisien dan rasio odds.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom koefisien dalam tabel koefisien dan rasio odds</li>
    <li>Kerangka: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey; kerangka kerja terkait: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kolom koefisien sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Istilah penyusunnya — kolom koefisien — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tabel koefisien dan rasio odds. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kolom koefisien diringkas oleh pakem cabang berikut: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kolom koefisien pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kolom koefisien dari awal sampai akhir: rumusan soal, penerapan pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey pada kolom koefisien, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kolom koefisien yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kolom koefisien dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel koefisien dan rasio odds. Ruang subbab sebelumnya ("Kolom peubah") dan subbab berikutnya ("Contoh pengisian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom peubah" sebagai bekal masuk; tanpa bekal itu, kolom koefisien kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh pengisian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kolom koefisien sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kolom koefisien rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam tabel koefisien dan rasio odds. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pengisian secara tepat dalam rangkaian tabel koefisien dan rasio odds. Pada akhir subbab, pembaca sanggup membedakan contoh pengisian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel koefisien dan rasio odds.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pengisian dalam tabel koefisien dan rasio odds</li>
    <li>Kerangka: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio; dimensi hitung terkait: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh pengisian sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Pembaca dikenalkan pada kosakata pokoknya — contoh pengisian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel koefisien dan rasio odds, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh pengisian diringkas oleh pakem cabang berikut: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh pengisian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh pengisian dari awal sampai akhir: rumusan soal, penerapan pakem metode momen lawan MLE maksimumkan L(theta) via log L pada contoh pengisian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh pengisian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh pengisian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel koefisien dan rasio odds. Ruang subbab sebelumnya ("Kolom koefisien") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom koefisien" sebagai bekal masuk; tanpa bekal itu, contoh pengisian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh pengisian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh pengisian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam tabel koefisien dan rasio odds. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian tabel koefisien dan rasio odds. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel koefisien dan rasio odds.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam tabel koefisien dan rasio odds</li>
    <li>Kerangka: bootstrap ambil ulang dengan pengembalian dan uji permutasi label; kerangka kerja terkait: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel koefisien dan rasio odds, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel koefisien dan rasio odds yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tabel koefisien dan rasio odds. Ruang subbab sebelumnya ("Contoh pengisian") dan subbab berikutnya ("Memeriksa kelayakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pengisian" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kelayakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem statistik deskriptif lawan inferensial: generalisasi tak pasti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kelayakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kelayakan secara tepat dalam rangkaian tabel koefisien dan rasio odds. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kelayakan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kelayakan dalam tabel koefisien dan rasio odds</li>
    <li>Kerangka: statistik deskriptif lawan inferensial: generalisasi tak pasti; dimensi hitung terkait: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kelayakan sebagaimana dirumuskan pakem cabang Statistika: khi-kuadrat independensi derajat bebas (b-1)(k-1) dan logistik odds ratio. Unsur istilah yang menyusunnya (memeriksa kelayakan) diurai lebih dulu, sebab kekeliruan pada tabel koefisien dan rasio odds umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kelayakan diringkas oleh pakem cabang berikut: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kelayakan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kelayakan dari awal sampai akhir: rumusan soal, penerapan pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey pada memeriksa kelayakan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kelayakan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kelayakan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel koefisien dan rasio odds. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kelayakan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal tabel koefisien dan rasio odds untuk dipakai pada bab berikutnya, "Kajian kasus model kejadian gagal mesin". Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem metode momen lawan MLE maksimumkan L(theta) via log L; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kelayakan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa kelayakan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam tabel koefisien dan rasio odds. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus model kejadian gagal mesin</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Regresi Logistik dan Model Linier Terumumkan" (Bidang Matematika, cabang Statistika, kelompok 07. Data Kategorik, Nonparametrik, dan Bayes). Isi bab bergerak melalui membaca data kegagalan mesin; Menganalisis model kegagalan; Menyimpulkan laju kegagalan; Menyusun laporan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kajian kasus model kejadian gagal mesin sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data kegagalan mesin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca data kegagalan mesin secara tepat dalam rangkaian kajian kasus model kejadian gagal mesin. Pada akhir subbab, pembaca sanggup membedakan membaca data kegagalan mesin dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kajian kasus model kejadian gagal mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data kegagalan mesin dalam kajian kasus model kejadian gagal mesin</li>
    <li>Kerangka: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku; dimensi hitung terkait: galat tipe I alarm palsu, tipe II, dan kuasa 1-beta</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah membaca data kegagalan mesin, dibaca persis dalam pakem cabang Statistika: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar. Istilah penyusunnya — membaca data kegagalan mesin — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus model kejadian gagal mesin. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks membaca data kegagalan mesin.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada membaca data kegagalan mesin, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus model kejadian gagal mesin yang memuat membaca data kegagalan mesin: diketahui dan ditanyakan ditulis lebih dulu, pakem sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT diterapkan pada membaca data kegagalan mesin baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada membaca data kegagalan mesin diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada membaca data kegagalan mesin, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus model kejadian gagal mesin. Ruang subbab berikutnya ("Menganalisis model kegagalan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca data kegagalan mesin meletakkan bekal bagi seluruh rangkaian kajian kasus model kejadian gagal mesin. Ke depan, hasilnya diteruskan ke "Menganalisis model kegagalan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Statistika, pokok ini bertumpu pada pakem ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Menganalisis model kegagalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menganalisis model kegagalan secara tepat dalam rangkaian kajian kasus model kejadian gagal mesin. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menganalisis model kegagalan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menganalisis model kegagalan dalam kajian kasus model kejadian gagal mesin</li>
    <li>Kerangka: EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar; kerangka kerja terkait: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menganalisis model kegagalan dipahami mengikuti pakem cabang Statistika — galat tipe I alarm palsu, tipe II, dan kuasa 1-beta. Unsur istilah yang menyusunnya (menganalisis model kegagalan) diurai lebih dulu, sebab kekeliruan pada kajian kasus model kejadian gagal mesin umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menganalisis model kegagalan bertumpu pada pakem cabang ini: data miring ke median-IQR, data simetris ke rata-rata-simpangan baku. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menganalisis model kegagalan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus model kejadian gagal mesin diambil kasus yang memuat menganalisis model kegagalan, lalu menganalisis model kegagalan dikerjakan mengikuti pakem metode momen lawan MLE maksimumkan L(theta) via log L sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menganalisis model kegagalan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menganalisis model kegagalan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus model kejadian gagal mesin. Ruang subbab sebelumnya ("Membaca data kegagalan mesin") dan subbab berikutnya ("Menyimpulkan laju kegagalan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca data kegagalan mesin" sebagai bekal masuk; tanpa bekal itu, menganalisis model kegagalan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan laju kegagalan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan kajian kasus model kejadian gagal mesin dengan pakem penduga tak bias, efisien, konsisten, dan cukup; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan laju kegagalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan laju kegagalan secara tepat dalam rangkaian kajian kasus model kejadian gagal mesin. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan laju kegagalan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan laju kegagalan dalam kajian kasus model kejadian gagal mesin</li>
    <li>Kerangka: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT; dimensi hitung terkait: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan laju kegagalan sebagaimana dirumuskan pakem cabang Statistika: sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan laju kegagalan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus model kejadian gagal mesin, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan laju kegagalan diringkas oleh pakem cabang berikut: penduga tak bias, efisien, konsisten, dan cukup. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan laju kegagalan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan laju kegagalan dari awal sampai akhir: rumusan soal, penerapan pakem metode momen lawan MLE maksimumkan L(theta) via log L pada menyimpulkan laju kegagalan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan laju kegagalan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan laju kegagalan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus model kejadian gagal mesin. Ruang subbab sebelumnya ("Menganalisis model kegagalan") dan subbab berikutnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menganalisis model kegagalan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan laju kegagalan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyusun laporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan laju kegagalan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun laporan secara tepat dalam rangkaian kajian kasus model kejadian gagal mesin. Pada akhir subbab, pembaca sanggup membedakan menyusun laporan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kajian kasus model kejadian gagal mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun laporan dalam kajian kasus model kejadian gagal mesin</li>
    <li>Kerangka: sebaran t Gosset 1908, khi-kuadrat (n-1)S2/sigma2, dan F rasio; kerangka kerja terkait: OLS minim jumlah kuadrat residu; VIF di atas 10 bermasalah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyusun laporan sebagaimana dirumuskan pakem cabang Statistika: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey. Pembaca dikenalkan pada kosakata pokoknya — menyusun laporan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus model kejadian gagal mesin, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyusun laporan diringkas oleh pakem cabang berikut: SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyusun laporan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyusun laporan dari awal sampai akhir: rumusan soal, penerapan pakem data miring ke median-IQR, data simetris ke rata-rata-simpangan baku pada menyusun laporan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyusun laporan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyusun laporan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus model kejadian gagal mesin. Ruang subbab sebelumnya ("Menyimpulkan laju kegagalan") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan laju kegagalan" sebagai bekal masuk; tanpa bekal itu, menyusun laporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Statistika ditopang oleh pakem EDA Tukey: distribusi, data hilang, pencilan boxplot, dan pencar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyusun laporan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyusun laporan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kajian kasus model kejadian gagal mesin. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SK 95 persen = kinerja prosedur jangka panjang, bukan peluang interval, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian kajian kasus model kejadian gagal mesin. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam kajian kasus model kejadian gagal mesin</li>
    <li>Kerangka: metode momen lawan MLE maksimumkan L(theta) via log L; dimensi hitung terkait: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Statistika — sebaran sampling: galat baku sigma/akar n dan aproksimasi CLT. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus model kejadian gagal mesin. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: ANOVA hanya menyatakan ada beda: lanjutkan post hoc Tukey. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus model kejadian gagal mesin diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem penduga tak bias, efisien, konsisten, dan cukup sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus model kejadian gagal mesin. Ruang subbab sebelumnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun laporan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok 07. Data Kategorik, Nonparametrik, dan Bayes. Dalam susunan cabang Statistika, subbab ini menempati simpul yang menghubungkan kajian kasus model kejadian gagal mesin dengan pakem data miring ke median-IQR, data simetris ke rata-rata-simpangan baku; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
