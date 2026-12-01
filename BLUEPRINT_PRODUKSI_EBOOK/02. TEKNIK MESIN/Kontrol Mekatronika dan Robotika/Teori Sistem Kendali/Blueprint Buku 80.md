<h1>Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</h1>

<h2>Daftar Bab Buku 80</h2>

<p><strong>Batas Cakupan:</strong> Pengantar kendali nonlinier dan modern: sistem nonlinier — karakteristik (multiple equilibrium, limit cycle), feedback linearization pengantar, gain scheduling; kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh water-level control; kendali prediktif model (MPC) — konsep prediksi berbasis model, horizon, constraint pengantar; kendali cerdas lainnya (neural network — pengantar, tanpa derivasi); kapan kendali cerdas dipilih dan keterbatasannya; arah riset terbuka. TIDAK membahas teori logika fuzzy penuh dan analisis keanggotaan mendalam (milik bidang 01 MATEMATIKA), tidak membahas machine learning dan neural network mendalam (milik cabang Kecerdasan Artifisial dan Pembelajaran Mesin di bidang 08 ILMU KOMPUTER), dan tidak membahas optimasi MPC numerik lengkap (di luar cakupan seri ini)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan arah riset terbuka". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Contoh penerapan gagasan arah riset terbuka</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian arah riset terbuka dan kedudukannya dalam bab ini; Mekanisme arah riset terbuka langkah demi langkah; Bukti, data, dan contoh pendukung arah riset terbuka; Penerapan arah riset terbuka pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan arah riset terbuka sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian arah riset terbuka dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian contoh penerapan gagasan arah riset terbuka. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arah riset terbuka dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian arah riset terbuka dalam contoh penerapan gagasan arah riset terbuka</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arah riset terbuka sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Pembaca dikenalkan pada kosakata pokoknya — arah riset terbuka — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan arah riset terbuka, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arah riset terbuka diringkas oleh pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arah riset terbuka pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arah riset terbuka dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada arah riset terbuka, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arah riset terbuka yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arah riset terbuka dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan arah riset terbuka. Ruang subbab berikutnya ("Mekanisme arah riset terbuka langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, arah riset terbuka meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan arah riset terbuka. Ke depan, hasilnya diteruskan ke "Mekanisme arah riset terbuka langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arah riset terbuka sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme arah riset terbuka langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian contoh penerapan gagasan arah riset terbuka. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arah riset terbuka dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme arah riset terbuka langkah demi langkah dalam contoh penerapan gagasan arah riset terbuka</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arah riset terbuka sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (arah riset terbuka) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan arah riset terbuka umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arah riset terbuka diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arah riset terbuka pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arah riset terbuka dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada arah riset terbuka, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arah riset terbuka yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arah riset terbuka dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan arah riset terbuka dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian arah riset terbuka dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian arah riset terbuka dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung arah riset terbuka", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arah riset terbuka sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada arah riset terbuka rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan arah riset terbuka. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung arah riset terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian contoh penerapan gagasan arah riset terbuka. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai arah riset terbuka — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan arah riset terbuka</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung arah riset terbuka pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arah riset terbuka sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Unsur istilah yang menyusunnya (arah riset terbuka) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan arah riset terbuka umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arah riset terbuka diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arah riset terbuka pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arah riset terbuka dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada arah riset terbuka, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arah riset terbuka yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arah riset terbuka dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan arah riset terbuka dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme arah riset terbuka langkah demi langkah") dan subbab berikutnya ("Penerapan arah riset terbuka pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme arah riset terbuka langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan arah riset terbuka pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arah riset terbuka sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan arah riset terbuka pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian contoh penerapan gagasan arah riset terbuka. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok arah riset terbuka tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan arah riset terbuka pada kasus nyata dalam contoh penerapan gagasan arah riset terbuka</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: arah riset terbuka dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — arah riset terbuka — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan arah riset terbuka, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada arah riset terbuka bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal arah riset terbuka dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan arah riset terbuka diambil kasus yang memuat arah riset terbuka, lalu arah riset terbuka dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data arah riset terbuka dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga arah riset terbuka harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan arah riset terbuka dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung arah riset terbuka") dan subbab berikutnya ("Salah tafsir yang lazim mengenai arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung arah riset terbuka" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai arah riset terbuka", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan arah riset terbuka dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada arah riset terbuka, kekeliruan khas pembaca adalah tertukar antara arah riset terbuka dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai arah riset terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian contoh penerapan gagasan arah riset terbuka. Pada akhir subbab, pembaca sanggup membedakan arah riset terbuka dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan arah riset terbuka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai arah riset terbuka dalam contoh penerapan gagasan arah riset terbuka</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: arah riset terbuka dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — arah riset terbuka — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan arah riset terbuka, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada arah riset terbuka bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal arah riset terbuka dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan arah riset terbuka diambil kasus yang memuat arah riset terbuka, lalu arah riset terbuka dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data arah riset terbuka dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga arah riset terbuka harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan arah riset terbuka dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan arah riset terbuka pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan arah riset terbuka pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait arah riset terbuka", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan arah riset terbuka dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada arah riset terbuka, kekeliruan khas pembaca adalah tertukar antara arah riset terbuka dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait arah riset terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian contoh penerapan gagasan arah riset terbuka. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arah riset terbuka dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait arah riset terbuka dalam contoh penerapan gagasan arah riset terbuka</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah arah riset terbuka, dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Unsur istilah yang menyusunnya (arah riset terbuka) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan arah riset terbuka umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks arah riset terbuka.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada arah riset terbuka, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan arah riset terbuka yang memuat arah riset terbuka: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada arah riset terbuka baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada arah riset terbuka diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada arah riset terbuka, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan arah riset terbuka dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai arah riset terbuka") dan subbab berikutnya ("Sejarah singkat pemahaman tentang arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai arah riset terbuka" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang arah riset terbuka", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang arah riset terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian contoh penerapan gagasan arah riset terbuka. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok arah riset terbuka tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang arah riset terbuka dalam contoh penerapan gagasan arah riset terbuka</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: arah riset terbuka dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — arah riset terbuka — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan arah riset terbuka. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada arah riset terbuka bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal arah riset terbuka dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan arah riset terbuka diambil kasus yang memuat arah riset terbuka, lalu arah riset terbuka dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data arah riset terbuka dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga arah riset terbuka harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan arah riset terbuka. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait arah riset terbuka" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan arah riset terbuka untuk dipakai pada bab berikutnya, "Bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan arah riset terbuka dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah; Bukti, data, dan contoh pendukung pengantar kendali nonlinier dan modern: sistem nonlinier —; Salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —; Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengantar kendali nonlinier — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pengantar kendali nonlinier dalam bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — langkah demi langkah pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengantar kendali nonlinier dan modern: sistem nonlinier —, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — pengantar kendali nonlinier; modern: sistem nonlinier — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — yang memuat pengantar kendali nonlinier: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada pengantar kendali nonlinier dan modern: sistem nonlinier — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengantar kendali nonlinier diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pengantar kendali nonlinier dan modern: sistem nonlinier — meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pengantar kendali nonlinier dan modern: sistem nonlinier — ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —. Pada akhir subbab, pembaca sanggup membedakan pengantar kendali nonlinier dari modern: sistem nonlinier — dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pengantar kendali nonlinier pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (pengantar kendali nonlinier; modern: sistem nonlinier —) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pengantar kendali nonlinier tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai pengantar kendali nonlinier dalam bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengantar kendali nonlinier dan modern: sistem nonlinier —, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (pengantar kendali nonlinier; modern: sistem nonlinier —) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — yang memuat pengantar kendali nonlinier: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada pengantar kendali nonlinier dan modern: sistem nonlinier — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengantar kendali nonlinier diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pengantar kendali nonlinier dan modern: sistem nonlinier —") dan subbab berikutnya ("Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pengantar kendali nonlinier dan modern: sistem nonlinier — ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengantar kendali nonlinier dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pengantar kendali nonlinier dalam bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengantar kendali nonlinier dan modern: sistem nonlinier — sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (pengantar kendali nonlinier; modern: sistem nonlinier —) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengantar kendali nonlinier dan modern: sistem nonlinier — diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengantar kendali nonlinier dan modern: sistem nonlinier — pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengantar kendali nonlinier dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada pengantar kendali nonlinier dan modern: sistem nonlinier —, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengantar kendali nonlinier yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengantar kendali nonlinier dan modern: sistem nonlinier — dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengantar kendali nonlinier dan modern: sistem nonlinier — sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengantar kendali nonlinier — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pengantar kendali nonlinier dalam bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (pengantar kendali nonlinier; modern: sistem nonlinier —) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pengantar kendali nonlinier tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pengantar kendali nonlinier dalam bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — pengantar kendali nonlinier; modern: sistem nonlinier — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —") dan subbab berikutnya ("Sintesis sementara mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pengantar kendali nonlinier dan modern: sistem nonlinier —, kekeliruan khas pembaca adalah tertukar antara pengantar kendali nonlinier dan modern: sistem nonlinier —, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengantar kendali nonlinier dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pengantar kendali nonlinier dalam bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — pengantar kendali nonlinier; modern: sistem nonlinier — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — untuk dipakai pada bab berikutnya, "Studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian kendali prediktif model (MPC) — konsep prediksi berbasis model dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model kendali prediktif model (MPC) — konsep prediksi berbasis model; Salah tafsir yang lazim mengenai kendali prediktif model (MPC) — konsep prediksi berbasis model; Pertanyaan terbuka terkait kendali prediktif model (MPC) — konsep prediksi berbasis model. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kendali prediktif model (MPC) — konsep prediksi berbasis model dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali prediktif model (MPC) — konsep prediksi berbasis model secara tepat dalam rangkaian studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kendali prediktif model (MPC) — konsep prediksi berbasis model dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kendali prediktif model (MPC) — konsep prediksi berbasis model dalam studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kendali prediktif model (MPC) — konsep prediksi berbasis model sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — kendali prediktif model (MPC) — konsep prediksi berbasis model — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kendali prediktif model (MPC) — konsep prediksi berbasis model diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kendali prediktif model (MPC) — konsep prediksi berbasis model pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kendali prediktif model (MPC) — konsep prediksi berbasis model dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada kendali prediktif model (MPC) — konsep prediksi berbasis model, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kendali prediktif model (MPC) — konsep prediksi berbasis model yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kendali prediktif model (MPC) — konsep prediksi berbasis model dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model kendali prediktif model (MPC) — konsep prediksi berbasis model") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kendali prediktif model (MPC) — konsep prediksi berbasis model meletakkan bekal bagi seluruh rangkaian studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kendali prediktif model (MPC) — konsep prediksi berbasis model", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kendali prediktif model (MPC) — konsep prediksi berbasis model sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model kendali prediktif model (MPC) — konsep prediksi berbasis model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali prediktif model (MPC) — konsep prediksi berbasis model secara tepat dalam rangkaian studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kendali prediktif model (MPC) — konsep prediksi berbasis model — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata</li>
    <li>Pokok kegagalan model kendali prediktif model (MPC) — konsep prediksi berbasis model pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali prediktif model (MPC) — konsep prediksi berbasis model dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (kendali prediktif model (MPC) — konsep prediksi berbasis model) diurai lebih dulu, sebab kekeliruan pada studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali prediktif model (MPC) — konsep prediksi berbasis model bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali prediktif model (MPC) — konsep prediksi berbasis model dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata diambil kasus yang memuat kendali prediktif model (MPC) — konsep prediksi berbasis model, lalu kendali prediktif model (MPC) — konsep prediksi berbasis model dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali prediktif model (MPC) — konsep prediksi berbasis model dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali prediktif model (MPC) — konsep prediksi berbasis model harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata. Ruang subbab sebelumnya ("Pengertian kendali prediktif model (MPC) — konsep prediksi berbasis model dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kendali prediktif model (MPC) — konsep prediksi berbasis model") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kendali prediktif model (MPC) — konsep prediksi berbasis model dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kendali prediktif model (MPC) — konsep prediksi berbasis model kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kendali prediktif model (MPC) — konsep prediksi berbasis model", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai kendali prediktif model (MPC) — konsep prediksi berbasis model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali prediktif model (MPC) — konsep prediksi berbasis model secara tepat dalam rangkaian studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kendali prediktif model (MPC) — konsep prediksi berbasis model tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kendali prediktif model (MPC) — konsep prediksi berbasis model dalam studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kendali prediktif model (MPC) — konsep prediksi berbasis model, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — kendali prediktif model (MPC) — konsep prediksi berbasis model — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kendali prediktif model (MPC) — konsep prediksi berbasis model.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kendali prediktif model (MPC) — konsep prediksi berbasis model, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata yang memuat kendali prediktif model (MPC) — konsep prediksi berbasis model: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada kendali prediktif model (MPC) — konsep prediksi berbasis model baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kendali prediktif model (MPC) — konsep prediksi berbasis model diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kendali prediktif model (MPC) — konsep prediksi berbasis model, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kendali prediktif model (MPC) — konsep prediksi berbasis model") dan subbab berikutnya ("Pertanyaan terbuka terkait kendali prediktif model (MPC) — konsep prediksi berbasis model") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kendali prediktif model (MPC) — konsep prediksi berbasis model" sebagai bekal masuk; tanpa bekal itu, kendali prediktif model (MPC) — konsep prediksi berbasis model kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kendali prediktif model (MPC) — konsep prediksi berbasis model", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kendali prediktif model (MPC) — konsep prediksi berbasis model ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait kendali prediktif model (MPC) — konsep prediksi berbasis model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali prediktif model (MPC) — konsep prediksi berbasis model secara tepat dalam rangkaian studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kendali prediktif model (MPC) — konsep prediksi berbasis model dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kendali prediktif model (MPC) — konsep prediksi berbasis model dalam studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kendali prediktif model (MPC) — konsep prediksi berbasis model sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — kendali prediktif model (MPC) — konsep prediksi berbasis model — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kendali prediktif model (MPC) — konsep prediksi berbasis model diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kendali prediktif model (MPC) — konsep prediksi berbasis model pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kendali prediktif model (MPC) — konsep prediksi berbasis model dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada kendali prediktif model (MPC) — konsep prediksi berbasis model, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kendali prediktif model (MPC) — konsep prediksi berbasis model yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kendali prediktif model (MPC) — konsep prediksi berbasis model dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kendali prediktif model (MPC) — konsep prediksi berbasis model") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kendali prediktif model (MPC) — konsep prediksi berbasis model" sebagai bekal masuk; tanpa bekal itu, kendali prediktif model (MPC) — konsep prediksi berbasis model kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kendali prediktif model (MPC) — konsep prediksi berbasis model sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali prediktif model (MPC) — konsep prediksi berbasis model secara tepat dalam rangkaian studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kendali prediktif model (MPC) — konsep prediksi berbasis model tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model dalam studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kendali prediktif model (MPC) — konsep prediksi berbasis model sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — kendali prediktif model (MPC) — konsep prediksi berbasis model — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kendali prediktif model (MPC) — konsep prediksi berbasis model diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kendali prediktif model (MPC) — konsep prediksi berbasis model pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kendali prediktif model (MPC) — konsep prediksi berbasis model dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada kendali prediktif model (MPC) — konsep prediksi berbasis model, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kendali prediktif model (MPC) — konsep prediksi berbasis model yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kendali prediktif model (MPC) — konsep prediksi berbasis model dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kendali prediktif model (MPC) — konsep prediksi berbasis model") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kendali prediktif model (MPC) — konsep prediksi berbasis model") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kendali prediktif model (MPC) — konsep prediksi berbasis model" sebagai bekal masuk; tanpa bekal itu, kendali prediktif model (MPC) — konsep prediksi berbasis model kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kendali prediktif model (MPC) — konsep prediksi berbasis model", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kendali prediktif model (MPC) — konsep prediksi berbasis model sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan kendali prediktif model (MPC) — konsep prediksi berbasis model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali prediktif model (MPC) — konsep prediksi berbasis model secara tepat dalam rangkaian studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan kendali prediktif model (MPC) — konsep prediksi berbasis model dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kendali prediktif model (MPC) — konsep prediksi berbasis model dalam studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kendali prediktif model (MPC) — konsep prediksi berbasis model, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — kendali prediktif model (MPC) — konsep prediksi berbasis model — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kendali prediktif model (MPC) — konsep prediksi berbasis model.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kendali prediktif model (MPC) — konsep prediksi berbasis model, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata yang memuat kendali prediktif model (MPC) — konsep prediksi berbasis model: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada kendali prediktif model (MPC) — konsep prediksi berbasis model baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kendali prediktif model (MPC) — konsep prediksi berbasis model diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kendali prediktif model (MPC) — konsep prediksi berbasis model, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model") dan subbab berikutnya ("Sintesis sementara mengenai kendali prediktif model (MPC) — konsep prediksi berbasis model") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model" sebagai bekal masuk; tanpa bekal itu, kendali prediktif model (MPC) — konsep prediksi berbasis model kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kendali prediktif model (MPC) — konsep prediksi berbasis model", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kendali prediktif model (MPC) — konsep prediksi berbasis model ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai kendali prediktif model (MPC) — konsep prediksi berbasis model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali prediktif model (MPC) — konsep prediksi berbasis model secara tepat dalam rangkaian studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan kendali prediktif model (MPC) — konsep prediksi berbasis model dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kendali prediktif model (MPC) — konsep prediksi berbasis model dalam studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali prediktif model (MPC) — konsep prediksi berbasis model dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (kendali prediktif model (MPC) — konsep prediksi berbasis model) diurai lebih dulu, sebab kekeliruan pada studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali prediktif model (MPC) — konsep prediksi berbasis model bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali prediktif model (MPC) — konsep prediksi berbasis model dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata diambil kasus yang memuat kendali prediktif model (MPC) — konsep prediksi berbasis model, lalu kendali prediktif model (MPC) — konsep prediksi berbasis model dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali prediktif model (MPC) — konsep prediksi berbasis model dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali prediktif model (MPC) — konsep prediksi berbasis model harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan kendali prediktif model (MPC) — konsep prediksi berbasis model") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan kendali prediktif model (MPC) — konsep prediksi berbasis model" sebagai bekal masuk; tanpa bekal itu, kendali prediktif model (MPC) — konsep prediksi berbasis model kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata untuk dipakai pada bab berikutnya, "Studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: kendali prediktif model (MPC) — konsep prediksi berbasis model pada sistem nyata dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh; Batas keabsahan dan kegagalan model kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh; Pertanyaan terbuka terkait kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh secara tepat dalam rangkaian studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kendali fuzzy — fuzzifikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kendali fuzzy — fuzzifikasi dalam studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata</li>
    <li>Pokok inference pada subbab ini</li>
    <li>Pokok defuzzifikasi pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — kendali fuzzy — fuzzifikasi; inference; defuzzifikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kendali fuzzy — fuzzifikasi dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kendali fuzzy — fuzzifikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh meletakkan bekal bagi seluruh rangkaian studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh secara tepat dalam rangkaian studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kendali fuzzy — fuzzifikasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata</li>
    <li>Pokok hubungan dasar kendali fuzzy — fuzzifikasi pada subbab ini</li>
    <li>Pokok inference pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (kendali fuzzy — fuzzifikasi; inference; defuzzifikasi) diurai lebih dulu, sebab kekeliruan pada studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata diambil kasus yang memuat kendali fuzzy — fuzzifikasi, lalu kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali fuzzy — fuzzifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata. Ruang subbab sebelumnya ("Pengertian kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh, kekeliruan khas pembaca adalah tertukar antara kendali fuzzy — fuzzifikasi dan inference, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh secara tepat dalam rangkaian studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan kendali fuzzy — fuzzifikasi dari inference dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata</li>
    <li>Pokok kegagalan model kendali fuzzy — fuzzifikasi pada subbab ini</li>
    <li>Pokok inference pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — kendali fuzzy — fuzzifikasi; inference; defuzzifikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata diambil kasus yang memuat kendali fuzzy — fuzzifikasi, lalu kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali fuzzy — fuzzifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh") dan subbab berikutnya ("Pertanyaan terbuka terkait kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh" sebagai bekal masuk; tanpa bekal itu, kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh secara tepat dalam rangkaian studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kendali fuzzy — fuzzifikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kendali fuzzy — fuzzifikasi dalam studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata</li>
    <li>Pokok inference pada subbab ini</li>
    <li>Pokok defuzzifikasi pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — kendali fuzzy — fuzzifikasi; inference; defuzzifikasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kendali fuzzy — fuzzifikasi dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kendali fuzzy — fuzzifikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh" sebagai bekal masuk; tanpa bekal itu, kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh secara tepat dalam rangkaian studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kendali fuzzy — fuzzifikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kendali fuzzy — fuzzifikasi dalam studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata</li>
    <li>Pokok inference pada subbab ini</li>
    <li>Pokok defuzzifikasi pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (kendali fuzzy — fuzzifikasi; inference; defuzzifikasi) diurai lebih dulu, sebab kekeliruan pada studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata diambil kasus yang memuat kendali fuzzy — fuzzifikasi, lalu kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali fuzzy — fuzzifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh" sebagai bekal masuk; tanpa bekal itu, kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh pada sistem nyata dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh; Mekanisme kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh langkah demi langkah; Batas keabsahan dan kegagalan model kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh; Teknik pengukuran yang terkait dengan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh secara tepat dalam rangkaian besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kendali fuzzy — fuzzifikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</li>
    <li>Pokok hubungan dasar kendali fuzzy — fuzzifikasi pada subbab ini</li>
    <li>Pokok inference pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — kendali fuzzy — fuzzifikasi; inference; defuzzifikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh diambil kasus yang memuat kendali fuzzy — fuzzifikasi, lalu kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali fuzzy — fuzzifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh. Ruang subbab berikutnya ("Mekanisme kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh. Ke depan, hasilnya diteruskan ke "Mekanisme kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh, kekeliruan khas pembaca adalah tertukar antara kendali fuzzy — fuzzifikasi dan inference, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh secara tepat dalam rangkaian besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kendali fuzzy — fuzzifikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kendali fuzzy — fuzzifikasi dalam besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</li>
    <li>Pokok inference pada subbab ini</li>
    <li>Pokok defuzzifikasi pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — kendali fuzzy — fuzzifikasi; inference; defuzzifikasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh yang memuat kendali fuzzy — fuzzifikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kendali fuzzy — fuzzifikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh" sebagai bekal masuk; tanpa bekal itu, kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer: rasio Laplace keluaran terhadap masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh secara tepat dalam rangkaian besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh. Pada akhir subbab, pembaca sanggup membedakan kendali fuzzy — fuzzifikasi dari inference dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</li>
    <li>Pokok kegagalan model kendali fuzzy — fuzzifikasi pada subbab ini</li>
    <li>Pokok inference pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — kendali fuzzy — fuzzifikasi; inference; defuzzifikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh diambil kasus yang memuat kendali fuzzy — fuzzifikasi, lalu kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali fuzzy — fuzzifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh. Ruang subbab sebelumnya ("Mekanisme kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh secara tepat dalam rangkaian besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kendali fuzzy — fuzzifikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kendali fuzzy — fuzzifikasi dalam besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</li>
    <li>Pokok inference pada subbab ini</li>
    <li>Pokok defuzzifikasi pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — kendali fuzzy — fuzzifikasi; inference; defuzzifikasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh diambil kasus yang memuat kendali fuzzy — fuzzifikasi, lalu kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali fuzzy — fuzzifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh" sebagai bekal masuk; tanpa bekal itu, kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh, kekeliruan khas pembaca adalah tertukar antara kendali fuzzy — fuzzifikasi dan inference, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh secara tepat dalam rangkaian besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kendali fuzzy — fuzzifikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kendali fuzzy — fuzzifikasi dalam besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</li>
    <li>Pokok inference pada subbab ini</li>
    <li>Pokok defuzzifikasi pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh, dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kendali fuzzy — fuzzifikasi; inference; defuzzifikasi) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh yang memuat kendali fuzzy — fuzzifikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kendali fuzzy — fuzzifikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh") dan subbab berikutnya ("Sintesis sementara mengenai kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh" sebagai bekal masuk; tanpa bekal itu, kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh secara tepat dalam rangkaian besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kendali fuzzy — fuzzifikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kendali fuzzy — fuzzifikasi dalam besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh</li>
    <li>Pokok inference pada subbab ini</li>
    <li>Pokok defuzzifikasi pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Istilah penyusunnya — kendali fuzzy — fuzzifikasi; inference; defuzzifikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh diambil kasus yang memuat kendali fuzzy — fuzzifikasi, lalu kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali fuzzy — fuzzifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh" sebagai bekal masuk; tanpa bekal itu, kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh untuk dipakai pada bab berikutnya, "Studi kasus: arah riset terbuka pada sistem nyata". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada kendali fuzzy — fuzzifikasi, inference, defuzzifikasi, contoh dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Studi kasus: arah riset terbuka pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar arah riset terbuka; Mekanisme arah riset terbuka langkah demi langkah; Bukti, data, dan contoh pendukung arah riset terbuka; Batas keabsahan dan kegagalan model arah riset terbuka. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: arah riset terbuka pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar arah riset terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian studi kasus: arah riset terbuka pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan arah riset terbuka dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: arah riset terbuka pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: arah riset terbuka pada sistem nyata</li>
    <li>Pokok hubungan dasar arah riset terbuka pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: arah riset terbuka dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (arah riset terbuka) diurai lebih dulu, sebab kekeliruan pada studi kasus: arah riset terbuka pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada arah riset terbuka bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal arah riset terbuka dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: arah riset terbuka pada sistem nyata diambil kasus yang memuat arah riset terbuka, lalu arah riset terbuka dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data arah riset terbuka dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga arah riset terbuka harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: arah riset terbuka pada sistem nyata. Ruang subbab berikutnya ("Mekanisme arah riset terbuka langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, arah riset terbuka meletakkan bekal bagi seluruh rangkaian studi kasus: arah riset terbuka pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme arah riset terbuka langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: arah riset terbuka pada sistem nyata dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada arah riset terbuka, kekeliruan khas pembaca adalah tertukar antara arah riset terbuka dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme arah riset terbuka langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian studi kasus: arah riset terbuka pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan arah riset terbuka dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: arah riset terbuka pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme arah riset terbuka langkah demi langkah dalam studi kasus: arah riset terbuka pada sistem nyata</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: arah riset terbuka dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — arah riset terbuka — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: arah riset terbuka pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada arah riset terbuka bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal arah riset terbuka dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: arah riset terbuka pada sistem nyata diambil kasus yang memuat arah riset terbuka, lalu arah riset terbuka dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data arah riset terbuka dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga arah riset terbuka harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: arah riset terbuka pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar arah riset terbuka") dan subbab berikutnya ("Bukti, data, dan contoh pendukung arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar arah riset terbuka" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung arah riset terbuka", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: arah riset terbuka pada sistem nyata dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada arah riset terbuka, kekeliruan khas pembaca adalah tertukar antara arah riset terbuka dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung arah riset terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian studi kasus: arah riset terbuka pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arah riset terbuka dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: arah riset terbuka pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung arah riset terbuka pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: arah riset terbuka dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — arah riset terbuka — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: arah riset terbuka pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada arah riset terbuka bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal arah riset terbuka dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: arah riset terbuka pada sistem nyata diambil kasus yang memuat arah riset terbuka, lalu arah riset terbuka dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data arah riset terbuka dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga arah riset terbuka harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: arah riset terbuka pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme arah riset terbuka langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme arah riset terbuka langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model arah riset terbuka", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: arah riset terbuka pada sistem nyata dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model arah riset terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian studi kasus: arah riset terbuka pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai arah riset terbuka — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: arah riset terbuka pada sistem nyata</li>
    <li>Pokok kegagalan model arah riset terbuka pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arah riset terbuka sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — arah riset terbuka — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: arah riset terbuka pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arah riset terbuka diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arah riset terbuka pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arah riset terbuka dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada arah riset terbuka, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arah riset terbuka yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arah riset terbuka dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: arah riset terbuka pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung arah riset terbuka") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung arah riset terbuka" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan arah riset terbuka", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arah riset terbuka sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan arah riset terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian studi kasus: arah riset terbuka pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok arah riset terbuka tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan arah riset terbuka dalam studi kasus: arah riset terbuka pada sistem nyata</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah arah riset terbuka, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (arah riset terbuka) diurai lebih dulu, sebab kekeliruan pada studi kasus: arah riset terbuka pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks arah riset terbuka.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada arah riset terbuka, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: arah riset terbuka pada sistem nyata yang memuat arah riset terbuka: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada arah riset terbuka baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada arah riset terbuka diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada arah riset terbuka, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: arah riset terbuka pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model arah riset terbuka" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: arah riset terbuka pada sistem nyata untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada arah riset terbuka ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tunak ditentukan tipe sistem dan bentuk masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui batas keabsahan dan kegagalan model pengantar kendali nonlinier dan modern: sistem nonlinier —; Salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —; Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —; Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier — sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengantar kendali nonlinier dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok kegagalan model pengantar kendali nonlinier pada subbab ini</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — pengantar kendali nonlinier; modern: sistem nonlinier — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pengantar kendali nonlinier dan modern: sistem nonlinier — meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pengantar kendali nonlinier tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai pengantar kendali nonlinier dalam batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — pengantar kendali nonlinier; modern: sistem nonlinier — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pengantar kendali nonlinier dan modern: sistem nonlinier —") dan subbab berikutnya ("Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pengantar kendali nonlinier dan modern: sistem nonlinier —, kekeliruan khas pembaca adalah tertukar antara pengantar kendali nonlinier dan modern: sistem nonlinier —, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —. Pada akhir subbab, pembaca sanggup membedakan pengantar kendali nonlinier dari modern: sistem nonlinier — dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pengantar kendali nonlinier dalam batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — pengantar kendali nonlinier; modern: sistem nonlinier — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengantar kendali nonlinier — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pengantar kendali nonlinier dalam batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengantar kendali nonlinier dan modern: sistem nonlinier —, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (pengantar kendali nonlinier; modern: sistem nonlinier —) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier — yang memuat pengantar kendali nonlinier: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada pengantar kendali nonlinier dan modern: sistem nonlinier — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengantar kendali nonlinier diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengantar kendali nonlinier dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dalam batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — pengantar kendali nonlinier; modern: sistem nonlinier — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier —. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier — untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian kapan kendali cerdas dipilih dan keterbatasannya dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung kapan kendali cerdas dipilih dan keterbatasannya; Batas keabsahan dan kegagalan model kapan kendali cerdas dipilih dan keterbatasannya; Pertanyaan terbuka terkait kapan kendali cerdas dipilih dan keterbatasannya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kapan kendali cerdas dipilih dan keterbatasannya dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan kendali cerdas dipilih — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kapan kendali cerdas dipilih dalam salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok keterbatasannya pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan kendali cerdas dipilih dan keterbatasannya, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Istilah penyusunnya — kapan kendali cerdas dipilih; keterbatasannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan kendali cerdas dipilih dan keterbatasannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan kendali cerdas dipilih dan keterbatasannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya yang memuat kapan kendali cerdas dipilih: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada kapan kendali cerdas dipilih dan keterbatasannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan kendali cerdas dipilih diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan kendali cerdas dipilih dan keterbatasannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kapan kendali cerdas dipilih dan keterbatasannya meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung kapan kendali cerdas dipilih dan keterbatasannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung kapan kendali cerdas dipilih dan keterbatasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya. Pada akhir subbab, pembaca sanggup membedakan kapan kendali cerdas dipilih dari keterbatasannya dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kapan kendali cerdas dipilih pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan kendali cerdas dipilih dan keterbatasannya dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (kapan kendali cerdas dipilih; keterbatasannya) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan kendali cerdas dipilih dan keterbatasannya bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan kendali cerdas dipilih dan keterbatasannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya diambil kasus yang memuat kapan kendali cerdas dipilih, lalu kapan kendali cerdas dipilih dan keterbatasannya dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan kendali cerdas dipilih dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan kendali cerdas dipilih dan keterbatasannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya. Ruang subbab sebelumnya ("Pengertian kapan kendali cerdas dipilih dan keterbatasannya dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kapan kendali cerdas dipilih dan keterbatasannya dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kapan kendali cerdas dipilih dan keterbatasannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kapan kendali cerdas dipilih dan keterbatasannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model kapan kendali cerdas dipilih dan keterbatasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan kendali cerdas dipilih — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok kegagalan model kapan kendali cerdas dipilih pada subbab ini</li>
    <li>Pokok keterbatasannya pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan kendali cerdas dipilih dan keterbatasannya dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Unsur istilah yang menyusunnya (kapan kendali cerdas dipilih; keterbatasannya) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan kendali cerdas dipilih dan keterbatasannya bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan kendali cerdas dipilih dan keterbatasannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya diambil kasus yang memuat kapan kendali cerdas dipilih, lalu kapan kendali cerdas dipilih dan keterbatasannya dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan kendali cerdas dipilih dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan kendali cerdas dipilih dan keterbatasannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kapan kendali cerdas dipilih dan keterbatasannya") dan subbab berikutnya ("Pertanyaan terbuka terkait kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kapan kendali cerdas dipilih dan keterbatasannya" sebagai bekal masuk; tanpa bekal itu, kapan kendali cerdas dipilih dan keterbatasannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kapan kendali cerdas dipilih dan keterbatasannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait kapan kendali cerdas dipilih dan keterbatasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan kendali cerdas dipilih — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kapan kendali cerdas dipilih dalam salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok keterbatasannya pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan kendali cerdas dipilih dan keterbatasannya dipahami mengikuti pakem kelompok Teori Sistem Kendali — PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Unsur istilah yang menyusunnya (kapan kendali cerdas dipilih; keterbatasannya) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan kendali cerdas dipilih dan keterbatasannya bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan kendali cerdas dipilih dan keterbatasannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya diambil kasus yang memuat kapan kendali cerdas dipilih, lalu kapan kendali cerdas dipilih dan keterbatasannya dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan kendali cerdas dipilih dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan kendali cerdas dipilih dan keterbatasannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kapan kendali cerdas dipilih dan keterbatasannya") dan subbab berikutnya ("Sintesis sementara mengenai kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kapan kendali cerdas dipilih dan keterbatasannya" sebagai bekal masuk; tanpa bekal itu, kapan kendali cerdas dipilih dan keterbatasannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kapan kendali cerdas dipilih dan keterbatasannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai kapan kendali cerdas dipilih dan keterbatasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan kendali cerdas dipilih tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kapan kendali cerdas dipilih dalam salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok keterbatasannya pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan kendali cerdas dipilih dan keterbatasannya sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kapan kendali cerdas dipilih; keterbatasannya) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan kendali cerdas dipilih dan keterbatasannya diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan kendali cerdas dipilih dan keterbatasannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan kendali cerdas dipilih dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada kapan kendali cerdas dipilih dan keterbatasannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan kendali cerdas dipilih yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan kendali cerdas dipilih dan keterbatasannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kapan kendali cerdas dipilih dan keterbatasannya" sebagai bekal masuk; tanpa bekal itu, kapan kendali cerdas dipilih dan keterbatasannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang kapan kendali cerdas dipilih dan keterbatasannya untuk dipakai pada bab berikutnya, "Model teoretis untuk arah riset terbuka". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan kendali cerdas dipilih dan keterbatasannya sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Model teoretis untuk arah riset terbuka</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian arah riset terbuka dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model arah riset terbuka; Salah tafsir yang lazim mengenai arah riset terbuka; Sejarah singkat pemahaman tentang arah riset terbuka. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk arah riset terbuka sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian arah riset terbuka dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian model teoretis untuk arah riset terbuka. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arah riset terbuka dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian arah riset terbuka dalam model teoretis untuk arah riset terbuka</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah arah riset terbuka, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — arah riset terbuka — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk arah riset terbuka, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks arah riset terbuka.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada arah riset terbuka, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk arah riset terbuka yang memuat arah riset terbuka: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada arah riset terbuka baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada arah riset terbuka diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada arah riset terbuka, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk arah riset terbuka dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, arah riset terbuka meletakkan bekal bagi seluruh rangkaian model teoretis untuk arah riset terbuka. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model arah riset terbuka", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model arah riset terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian model teoretis untuk arah riset terbuka. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai arah riset terbuka — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk arah riset terbuka</li>
    <li>Pokok kegagalan model arah riset terbuka pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arah riset terbuka sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — arah riset terbuka — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk arah riset terbuka, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arah riset terbuka diringkas oleh pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arah riset terbuka pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arah riset terbuka dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada arah riset terbuka, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arah riset terbuka yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arah riset terbuka dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk arah riset terbuka dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian arah riset terbuka dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian arah riset terbuka dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai arah riset terbuka", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arah riset terbuka sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai arah riset terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian model teoretis untuk arah riset terbuka. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arah riset terbuka dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai arah riset terbuka dalam model teoretis untuk arah riset terbuka</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arah riset terbuka sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — arah riset terbuka — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk arah riset terbuka, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arah riset terbuka diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arah riset terbuka pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arah riset terbuka dari awal sampai akhir: rumusan soal, penerapan pakem margin gain dan fasa Bode mengukur kestabilan relatif pada arah riset terbuka, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arah riset terbuka yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arah riset terbuka dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk arah riset terbuka dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model arah riset terbuka") dan subbab berikutnya ("Sejarah singkat pemahaman tentang arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model arah riset terbuka" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang arah riset terbuka", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arah riset terbuka sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada arah riset terbuka rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk arah riset terbuka. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem root locus Evans (1948): jejak kutub saat gain berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang arah riset terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian model teoretis untuk arah riset terbuka. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok arah riset terbuka tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang arah riset terbuka dalam model teoretis untuk arah riset terbuka</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah arah riset terbuka, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Pembaca dikenalkan pada kosakata pokoknya — arah riset terbuka — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk arah riset terbuka, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks arah riset terbuka.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada arah riset terbuka, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk arah riset terbuka yang memuat arah riset terbuka: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada arah riset terbuka baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada arah riset terbuka diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada arah riset terbuka, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk arah riset terbuka. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai arah riset terbuka") dan subbab berikutnya ("Sintesis sementara mengenai arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai arah riset terbuka" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai arah riset terbuka", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai arah riset terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian model teoretis untuk arah riset terbuka. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arah riset terbuka dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai arah riset terbuka dalam model teoretis untuk arah riset terbuka</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arah riset terbuka sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — arah riset terbuka — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk arah riset terbuka. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arah riset terbuka diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arah riset terbuka pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arah riset terbuka dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada arah riset terbuka, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arah riset terbuka yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arah riset terbuka dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk arah riset terbuka. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang arah riset terbuka" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk arah riset terbuka untuk dipakai pada bab berikutnya, "Kapan kendali cerdas dipilih dan keterbatasannya". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arah riset terbuka sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kapan kendali cerdas dipilih dan keterbatasannya</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar kapan kendali cerdas dipilih dan keterbatasannya; Bukti, data, dan contoh pendukung kapan kendali cerdas dipilih dan keterbatasannya; Salah tafsir yang lazim mengenai kapan kendali cerdas dipilih dan keterbatasannya; Sejarah singkat pemahaman tentang kapan kendali cerdas dipilih dan keterbatasannya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kapan kendali cerdas dipilih dan keterbatasannya sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar kapan kendali cerdas dipilih dan keterbatasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian kapan kendali cerdas dipilih dan keterbatasannya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kapan kendali cerdas dipilih dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok hubungan dasar kapan kendali cerdas dipilih pada subbab ini</li>
    <li>Pokok keterbatasannya pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan kendali cerdas dipilih dan keterbatasannya, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Istilah penyusunnya — kapan kendali cerdas dipilih; keterbatasannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kapan kendali cerdas dipilih dan keterbatasannya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan kendali cerdas dipilih dan keterbatasannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan kendali cerdas dipilih dan keterbatasannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kapan kendali cerdas dipilih dan keterbatasannya yang memuat kapan kendali cerdas dipilih: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada kapan kendali cerdas dipilih dan keterbatasannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan kendali cerdas dipilih diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan kendali cerdas dipilih dan keterbatasannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kapan kendali cerdas dipilih dan keterbatasannya dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kapan kendali cerdas dipilih dan keterbatasannya meletakkan bekal bagi seluruh rangkaian kapan kendali cerdas dipilih dan keterbatasannya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung kapan kendali cerdas dipilih dan keterbatasannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kapan kendali cerdas dipilih dan keterbatasannya ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung kapan kendali cerdas dipilih dan keterbatasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian kapan kendali cerdas dipilih dan keterbatasannya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kapan kendali cerdas dipilih dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kapan kendali cerdas dipilih pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan kendali cerdas dipilih dan keterbatasannya dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — kapan kendali cerdas dipilih; keterbatasannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kapan kendali cerdas dipilih dan keterbatasannya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan kendali cerdas dipilih dan keterbatasannya bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan kendali cerdas dipilih dan keterbatasannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kapan kendali cerdas dipilih dan keterbatasannya diambil kasus yang memuat kapan kendali cerdas dipilih, lalu kapan kendali cerdas dipilih dan keterbatasannya dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan kendali cerdas dipilih dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan kendali cerdas dipilih dan keterbatasannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kapan kendali cerdas dipilih dan keterbatasannya. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kapan kendali cerdas dipilih dan keterbatasannya") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kapan kendali cerdas dipilih dan keterbatasannya" sebagai bekal masuk; tanpa bekal itu, kapan kendali cerdas dipilih dan keterbatasannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kapan kendali cerdas dipilih dan keterbatasannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan kapan kendali cerdas dipilih dan keterbatasannya dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai kapan kendali cerdas dipilih dan keterbatasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian kapan kendali cerdas dipilih dan keterbatasannya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan kendali cerdas dipilih — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kapan kendali cerdas dipilih dalam kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok keterbatasannya pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan kendali cerdas dipilih dan keterbatasannya dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — kapan kendali cerdas dipilih; keterbatasannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kapan kendali cerdas dipilih dan keterbatasannya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan kendali cerdas dipilih dan keterbatasannya bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan kendali cerdas dipilih dan keterbatasannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kapan kendali cerdas dipilih dan keterbatasannya diambil kasus yang memuat kapan kendali cerdas dipilih, lalu kapan kendali cerdas dipilih dan keterbatasannya dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan kendali cerdas dipilih dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan kendali cerdas dipilih dan keterbatasannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kapan kendali cerdas dipilih dan keterbatasannya. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kapan kendali cerdas dipilih dan keterbatasannya") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kapan kendali cerdas dipilih dan keterbatasannya" sebagai bekal masuk; tanpa bekal itu, kapan kendali cerdas dipilih dan keterbatasannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kapan kendali cerdas dipilih dan keterbatasannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan kapan kendali cerdas dipilih dan keterbatasannya dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kapan kendali cerdas dipilih dan keterbatasannya, kekeliruan khas pembaca adalah tertukar antara kapan kendali cerdas dipilih dan keterbatasannya, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang kapan kendali cerdas dipilih dan keterbatasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian kapan kendali cerdas dipilih dan keterbatasannya. Pada akhir subbab, pembaca sanggup membedakan kapan kendali cerdas dipilih dari keterbatasannya dan memilih pendekatan yang tepat untuk masing-masing di dalam kapan kendali cerdas dipilih dan keterbatasannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kapan kendali cerdas dipilih dalam kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok keterbatasannya pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan kendali cerdas dipilih dan keterbatasannya, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — kapan kendali cerdas dipilih; keterbatasannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kapan kendali cerdas dipilih dan keterbatasannya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan kendali cerdas dipilih dan keterbatasannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan kendali cerdas dipilih dan keterbatasannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kapan kendali cerdas dipilih dan keterbatasannya yang memuat kapan kendali cerdas dipilih: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada kapan kendali cerdas dipilih dan keterbatasannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan kendali cerdas dipilih diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan kendali cerdas dipilih dan keterbatasannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kapan kendali cerdas dipilih dan keterbatasannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kapan kendali cerdas dipilih dan keterbatasannya") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kapan kendali cerdas dipilih dan keterbatasannya" sebagai bekal masuk; tanpa bekal itu, kapan kendali cerdas dipilih dan keterbatasannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kapan kendali cerdas dipilih dan keterbatasannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan kapan kendali cerdas dipilih dan keterbatasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian kapan kendali cerdas dipilih dan keterbatasannya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kapan kendali cerdas dipilih dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kapan kendali cerdas dipilih dalam kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok keterbatasannya pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan kendali cerdas dipilih dan keterbatasannya sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — kapan kendali cerdas dipilih; keterbatasannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kapan kendali cerdas dipilih dan keterbatasannya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan kendali cerdas dipilih dan keterbatasannya diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan kendali cerdas dipilih dan keterbatasannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan kendali cerdas dipilih dari awal sampai akhir: rumusan soal, penerapan pakem margin gain dan fasa Bode mengukur kestabilan relatif pada kapan kendali cerdas dipilih dan keterbatasannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan kendali cerdas dipilih yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan kendali cerdas dipilih dan keterbatasannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kapan kendali cerdas dipilih dan keterbatasannya. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kapan kendali cerdas dipilih dan keterbatasannya") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kapan kendali cerdas dipilih dan keterbatasannya" sebagai bekal masuk; tanpa bekal itu, kapan kendali cerdas dipilih dan keterbatasannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kapan kendali cerdas dipilih dan keterbatasannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan kendali cerdas dipilih dan keterbatasannya sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kapan kendali cerdas dipilih dan keterbatasannya rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kapan kendali cerdas dipilih dan keterbatasannya. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam kapan kendali cerdas dipilih dan keterbatasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian kapan kendali cerdas dipilih dan keterbatasannya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan kendali cerdas dipilih — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kapan kendali cerdas dipilih dalam kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok keterbatasannya pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan kendali cerdas dipilih dan keterbatasannya sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — kapan kendali cerdas dipilih; keterbatasannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kapan kendali cerdas dipilih dan keterbatasannya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan kendali cerdas dipilih dan keterbatasannya diringkas oleh pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan kendali cerdas dipilih dan keterbatasannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan kendali cerdas dipilih dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada kapan kendali cerdas dipilih dan keterbatasannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan kendali cerdas dipilih yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan kendali cerdas dipilih dan keterbatasannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kapan kendali cerdas dipilih dan keterbatasannya. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan kapan kendali cerdas dipilih dan keterbatasannya" sebagai bekal masuk; tanpa bekal itu, kapan kendali cerdas dipilih dan keterbatasannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kapan kendali cerdas dipilih dan keterbatasannya untuk dipakai pada bab berikutnya, "Keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan kendali cerdas dipilih dan keterbatasannya sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar pengantar kendali nonlinier dan modern: sistem nonlinier —; Mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah; Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata; Batas keabsahan dan kegagalan model pengantar kendali nonlinier dan modern: sistem nonlinier —. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengantar kendali nonlinier — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar pengantar kendali nonlinier pada subbab ini</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengantar kendali nonlinier dan modern: sistem nonlinier —, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — pengantar kendali nonlinier; modern: sistem nonlinier — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini yang memuat pengantar kendali nonlinier: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada pengantar kendali nonlinier dan modern: sistem nonlinier — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengantar kendali nonlinier diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pengantar kendali nonlinier dan modern: sistem nonlinier — meletakkan bekal bagi seluruh rangkaian keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pengantar kendali nonlinier dan modern: sistem nonlinier — ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengantar kendali nonlinier — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pengantar kendali nonlinier dalam keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini</li>
    <li>Pokok modern: sistem nonlinier — langkah demi langkah pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (pengantar kendali nonlinier; modern: sistem nonlinier —) diurai lebih dulu, sebab kekeliruan pada keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pengantar kendali nonlinier dan modern: sistem nonlinier —") dan subbab berikutnya ("Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pengantar kendali nonlinier dan modern: sistem nonlinier —, kekeliruan khas pembaca adalah tertukar antara pengantar kendali nonlinier dan modern: sistem nonlinier —, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengantar kendali nonlinier dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pengantar kendali nonlinier dalam keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini</li>
    <li>Pokok modern: sistem nonlinier — pada kasus nyata pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — pengantar kendali nonlinier; modern: sistem nonlinier — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pengantar kendali nonlinier dan modern: sistem nonlinier —, kekeliruan khas pembaca adalah tertukar antara pengantar kendali nonlinier dan modern: sistem nonlinier —, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengantar kendali nonlinier — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model pengantar kendali nonlinier pada subbab ini</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengantar kendali nonlinier dan modern: sistem nonlinier —, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — pengantar kendali nonlinier; modern: sistem nonlinier — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini yang memuat pengantar kendali nonlinier: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada pengantar kendali nonlinier dan modern: sistem nonlinier — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengantar kendali nonlinier diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan pengantar kendali nonlinier dari modern: sistem nonlinier — dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pengantar kendali nonlinier dalam keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengantar kendali nonlinier dan modern: sistem nonlinier — sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — pengantar kendali nonlinier; modern: sistem nonlinier — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengantar kendali nonlinier dan modern: sistem nonlinier — diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengantar kendali nonlinier dan modern: sistem nonlinier — pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengantar kendali nonlinier dari awal sampai akhir: rumusan soal, penerapan pakem margin gain dan fasa Bode mengukur kestabilan relatif pada pengantar kendali nonlinier dan modern: sistem nonlinier —, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengantar kendali nonlinier yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengantar kendali nonlinier dan modern: sistem nonlinier — dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan pengantar kendali nonlinier dan modern: sistem nonlinier — dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengantar kendali nonlinier dan modern: sistem nonlinier — sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —; Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —; Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —; Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier — sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —. Pada akhir subbab, pembaca sanggup membedakan pengantar kendali nonlinier dari modern: sistem nonlinier — dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai pengantar kendali nonlinier dalam parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — pengantar kendali nonlinier; modern: sistem nonlinier — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —. Ruang subbab berikutnya ("Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pengantar kendali nonlinier dan modern: sistem nonlinier — meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pengantar kendali nonlinier dan modern: sistem nonlinier —, kekeliruan khas pembaca adalah tertukar antara pengantar kendali nonlinier dan modern: sistem nonlinier —, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengantar kendali nonlinier dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pengantar kendali nonlinier dalam parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — pengantar kendali nonlinier; modern: sistem nonlinier — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengantar kendali nonlinier — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pengantar kendali nonlinier dalam parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (pengantar kendali nonlinier; modern: sistem nonlinier —) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengantar kendali nonlinier — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pengantar kendali nonlinier dalam parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengantar kendali nonlinier dan modern: sistem nonlinier — sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — pengantar kendali nonlinier; modern: sistem nonlinier — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengantar kendali nonlinier dan modern: sistem nonlinier — diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengantar kendali nonlinier dan modern: sistem nonlinier — pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengantar kendali nonlinier dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada pengantar kendali nonlinier dan modern: sistem nonlinier —, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengantar kendali nonlinier yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengantar kendali nonlinier dan modern: sistem nonlinier — dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengantar kendali nonlinier dan modern: sistem nonlinier — sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pengantar kendali nonlinier dan modern: sistem nonlinier — rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengantar kendali nonlinier dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dalam parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (pengantar kendali nonlinier; modern: sistem nonlinier —) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier — untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian kendali cerdas lainnya (neural network — pengantar, tanpa dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar kendali cerdas lainnya (neural network — pengantar, tanpa; Mekanisme kendali cerdas lainnya (neural network — pengantar, tanpa langkah demi langkah; Penerapan kendali cerdas lainnya (neural network — pengantar, tanpa pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kendali cerdas lainnya (neural network — pengantar, tanpa dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali cerdas lainnya (neural network — pengantar, tanpa secara tepat dalam rangkaian pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Pada akhir subbab, pembaca sanggup membedakan kendali cerdas lainnya (neural network — pengantar dari tanpa dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kendali cerdas lainnya (neural network — pengantar dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa</li>
    <li>Pokok tanpa pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali cerdas lainnya (neural network — pengantar, tanpa dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — kendali cerdas lainnya (neural network — pengantar; tanpa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali cerdas lainnya (neural network — pengantar, tanpa bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali cerdas lainnya (neural network — pengantar, tanpa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa diambil kasus yang memuat kendali cerdas lainnya (neural network — pengantar, lalu kendali cerdas lainnya (neural network — pengantar, tanpa dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali cerdas lainnya (neural network — pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali cerdas lainnya (neural network — pengantar, tanpa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar kendali cerdas lainnya (neural network — pengantar, tanpa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kendali cerdas lainnya (neural network — pengantar, tanpa meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar kendali cerdas lainnya (neural network — pengantar, tanpa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar kendali cerdas lainnya (neural network — pengantar, tanpa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali cerdas lainnya (neural network — pengantar, tanpa secara tepat dalam rangkaian pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kendali cerdas lainnya (neural network — pengantar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa</li>
    <li>Pokok hubungan dasar kendali cerdas lainnya (neural network — pengantar pada subbab ini</li>
    <li>Pokok tanpa pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kendali cerdas lainnya (neural network — pengantar, tanpa, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — kendali cerdas lainnya (neural network — pengantar; tanpa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kendali cerdas lainnya (neural network — pengantar, tanpa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kendali cerdas lainnya (neural network — pengantar, tanpa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa yang memuat kendali cerdas lainnya (neural network — pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada kendali cerdas lainnya (neural network — pengantar, tanpa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kendali cerdas lainnya (neural network — pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kendali cerdas lainnya (neural network — pengantar, tanpa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian kendali cerdas lainnya (neural network — pengantar, tanpa dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme kendali cerdas lainnya (neural network — pengantar, tanpa langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kendali cerdas lainnya (neural network — pengantar, tanpa dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kendali cerdas lainnya (neural network — pengantar, tanpa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme kendali cerdas lainnya (neural network — pengantar, tanpa langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kendali cerdas lainnya (neural network — pengantar, tanpa ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme kendali cerdas lainnya (neural network — pengantar, tanpa langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali cerdas lainnya (neural network — pengantar, tanpa secara tepat dalam rangkaian pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kendali cerdas lainnya (neural network — pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kendali cerdas lainnya (neural network — pengantar dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa</li>
    <li>Pokok tanpa langkah demi langkah pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kendali cerdas lainnya (neural network — pengantar, tanpa sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — kendali cerdas lainnya (neural network — pengantar; tanpa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kendali cerdas lainnya (neural network — pengantar, tanpa diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kendali cerdas lainnya (neural network — pengantar, tanpa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kendali cerdas lainnya (neural network — pengantar dari awal sampai akhir: rumusan soal, penerapan pakem galat tunak ditentukan tipe sistem dan bentuk masukan pada kendali cerdas lainnya (neural network — pengantar, tanpa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kendali cerdas lainnya (neural network — pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kendali cerdas lainnya (neural network — pengantar, tanpa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kendali cerdas lainnya (neural network — pengantar, tanpa") dan subbab berikutnya ("Penerapan kendali cerdas lainnya (neural network — pengantar, tanpa pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kendali cerdas lainnya (neural network — pengantar, tanpa" sebagai bekal masuk; tanpa bekal itu, kendali cerdas lainnya (neural network — pengantar, tanpa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan kendali cerdas lainnya (neural network — pengantar, tanpa pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kendali cerdas lainnya (neural network — pengantar, tanpa sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kendali cerdas lainnya (neural network — pengantar, tanpa rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan kendali cerdas lainnya (neural network — pengantar, tanpa pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali cerdas lainnya (neural network — pengantar, tanpa secara tepat dalam rangkaian pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kendali cerdas lainnya (neural network — pengantar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kendali cerdas lainnya (neural network — pengantar dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa</li>
    <li>Pokok tanpa pada kasus nyata pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kendali cerdas lainnya (neural network — pengantar, tanpa, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (kendali cerdas lainnya (neural network — pengantar; tanpa) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kendali cerdas lainnya (neural network — pengantar, tanpa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kendali cerdas lainnya (neural network — pengantar, tanpa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa yang memuat kendali cerdas lainnya (neural network — pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada kendali cerdas lainnya (neural network — pengantar, tanpa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kendali cerdas lainnya (neural network — pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kendali cerdas lainnya (neural network — pengantar, tanpa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme kendali cerdas lainnya (neural network — pengantar, tanpa langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait kendali cerdas lainnya (neural network — pengantar, tanpa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kendali cerdas lainnya (neural network — pengantar, tanpa langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kendali cerdas lainnya (neural network — pengantar, tanpa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kendali cerdas lainnya (neural network — pengantar, tanpa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kendali cerdas lainnya (neural network — pengantar, tanpa ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait kendali cerdas lainnya (neural network — pengantar, tanpa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali cerdas lainnya (neural network — pengantar, tanpa secara tepat dalam rangkaian pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Pada akhir subbab, pembaca sanggup membedakan kendali cerdas lainnya (neural network — pengantar dari tanpa dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kendali cerdas lainnya (neural network — pengantar dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa</li>
    <li>Pokok tanpa pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kendali cerdas lainnya (neural network — pengantar, tanpa, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — kendali cerdas lainnya (neural network — pengantar; tanpa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kendali cerdas lainnya (neural network — pengantar, tanpa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kendali cerdas lainnya (neural network — pengantar, tanpa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa yang memuat kendali cerdas lainnya (neural network — pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada kendali cerdas lainnya (neural network — pengantar, tanpa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kendali cerdas lainnya (neural network — pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kendali cerdas lainnya (neural network — pengantar, tanpa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Ruang subbab sebelumnya ("Penerapan kendali cerdas lainnya (neural network — pengantar, tanpa pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kendali cerdas lainnya (neural network — pengantar, tanpa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kendali cerdas lainnya (neural network — pengantar, tanpa pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kendali cerdas lainnya (neural network — pengantar, tanpa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kendali cerdas lainnya (neural network — pengantar, tanpa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam kendali cerdas lainnya (neural network — pengantar, tanpa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali cerdas lainnya (neural network — pengantar, tanpa secara tepat dalam rangkaian pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kendali cerdas lainnya (neural network — pengantar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kendali cerdas lainnya (neural network — pengantar dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa</li>
    <li>Pokok tanpa pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali cerdas lainnya (neural network — pengantar, tanpa dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kendali cerdas lainnya (neural network — pengantar; tanpa) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali cerdas lainnya (neural network — pengantar, tanpa bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali cerdas lainnya (neural network — pengantar, tanpa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa diambil kasus yang memuat kendali cerdas lainnya (neural network — pengantar, lalu kendali cerdas lainnya (neural network — pengantar, tanpa dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali cerdas lainnya (neural network — pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali cerdas lainnya (neural network — pengantar, tanpa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kendali cerdas lainnya (neural network — pengantar, tanpa") dan subbab berikutnya ("Sintesis sementara mengenai kendali cerdas lainnya (neural network — pengantar, tanpa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kendali cerdas lainnya (neural network — pengantar, tanpa" sebagai bekal masuk; tanpa bekal itu, kendali cerdas lainnya (neural network — pengantar, tanpa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kendali cerdas lainnya (neural network — pengantar, tanpa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai kendali cerdas lainnya (neural network — pengantar, tanpa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali cerdas lainnya (neural network — pengantar, tanpa secara tepat dalam rangkaian pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kendali cerdas lainnya (neural network — pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kendali cerdas lainnya (neural network — pengantar dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa</li>
    <li>Pokok tanpa pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali cerdas lainnya (neural network — pengantar, tanpa dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (kendali cerdas lainnya (neural network — pengantar; tanpa) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali cerdas lainnya (neural network — pengantar, tanpa bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali cerdas lainnya (neural network — pengantar, tanpa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa diambil kasus yang memuat kendali cerdas lainnya (neural network — pengantar, lalu kendali cerdas lainnya (neural network — pengantar, tanpa dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali cerdas lainnya (neural network — pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali cerdas lainnya (neural network — pengantar, tanpa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam kendali cerdas lainnya (neural network — pengantar, tanpa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam kendali cerdas lainnya (neural network — pengantar, tanpa" sebagai bekal masuk; tanpa bekal itu, kendali cerdas lainnya (neural network — pengantar, tanpa kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa untuk dipakai pada bab berikutnya, "Mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar kendali cerdas lainnya (neural network — pengantar, tanpa dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian kendali cerdas lainnya (neural network — pengantar, tanpa dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar kendali cerdas lainnya (neural network — pengantar, tanpa; Mekanisme kendali cerdas lainnya (neural network — pengantar, tanpa langkah demi langkah; Pertanyaan terbuka terkait kendali cerdas lainnya (neural network — pengantar, tanpa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kendali cerdas lainnya (neural network — pengantar, tanpa dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali cerdas lainnya (neural network — pengantar, tanpa secara tepat dalam rangkaian mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa. Pada akhir subbab, pembaca sanggup membedakan kendali cerdas lainnya (neural network — pengantar dari tanpa dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kendali cerdas lainnya (neural network — pengantar dalam mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa</li>
    <li>Pokok tanpa pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kendali cerdas lainnya (neural network — pengantar, tanpa sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — kendali cerdas lainnya (neural network — pengantar; tanpa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kendali cerdas lainnya (neural network — pengantar, tanpa diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kendali cerdas lainnya (neural network — pengantar, tanpa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kendali cerdas lainnya (neural network — pengantar dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada kendali cerdas lainnya (neural network — pengantar, tanpa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kendali cerdas lainnya (neural network — pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kendali cerdas lainnya (neural network — pengantar, tanpa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar kendali cerdas lainnya (neural network — pengantar, tanpa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kendali cerdas lainnya (neural network — pengantar, tanpa meletakkan bekal bagi seluruh rangkaian mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar kendali cerdas lainnya (neural network — pengantar, tanpa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kendali cerdas lainnya (neural network — pengantar, tanpa sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar kendali cerdas lainnya (neural network — pengantar, tanpa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali cerdas lainnya (neural network — pengantar, tanpa secara tepat dalam rangkaian mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kendali cerdas lainnya (neural network — pengantar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa</li>
    <li>Pokok hubungan dasar kendali cerdas lainnya (neural network — pengantar pada subbab ini</li>
    <li>Pokok tanpa pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kendali cerdas lainnya (neural network — pengantar, tanpa, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (kendali cerdas lainnya (neural network — pengantar; tanpa) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kendali cerdas lainnya (neural network — pengantar, tanpa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kendali cerdas lainnya (neural network — pengantar, tanpa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa yang memuat kendali cerdas lainnya (neural network — pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada kendali cerdas lainnya (neural network — pengantar, tanpa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kendali cerdas lainnya (neural network — pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kendali cerdas lainnya (neural network — pengantar, tanpa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian kendali cerdas lainnya (neural network — pengantar, tanpa dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme kendali cerdas lainnya (neural network — pengantar, tanpa langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kendali cerdas lainnya (neural network — pengantar, tanpa dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kendali cerdas lainnya (neural network — pengantar, tanpa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme kendali cerdas lainnya (neural network — pengantar, tanpa langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kendali cerdas lainnya (neural network — pengantar, tanpa ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (margin gain dan fasa Bode mengukur kestabilan relatif); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme kendali cerdas lainnya (neural network — pengantar, tanpa langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali cerdas lainnya (neural network — pengantar, tanpa secara tepat dalam rangkaian mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kendali cerdas lainnya (neural network — pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kendali cerdas lainnya (neural network — pengantar dalam mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa</li>
    <li>Pokok tanpa langkah demi langkah pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kendali cerdas lainnya (neural network — pengantar, tanpa sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — kendali cerdas lainnya (neural network — pengantar; tanpa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kendali cerdas lainnya (neural network — pengantar, tanpa diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kendali cerdas lainnya (neural network — pengantar, tanpa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kendali cerdas lainnya (neural network — pengantar dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada kendali cerdas lainnya (neural network — pengantar, tanpa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kendali cerdas lainnya (neural network — pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kendali cerdas lainnya (neural network — pengantar, tanpa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kendali cerdas lainnya (neural network — pengantar, tanpa") dan subbab berikutnya ("Pertanyaan terbuka terkait kendali cerdas lainnya (neural network — pengantar, tanpa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kendali cerdas lainnya (neural network — pengantar, tanpa" sebagai bekal masuk; tanpa bekal itu, kendali cerdas lainnya (neural network — pengantar, tanpa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kendali cerdas lainnya (neural network — pengantar, tanpa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kendali cerdas lainnya (neural network — pengantar, tanpa sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kendali cerdas lainnya (neural network — pengantar, tanpa rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait kendali cerdas lainnya (neural network — pengantar, tanpa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali cerdas lainnya (neural network — pengantar, tanpa secara tepat dalam rangkaian mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kendali cerdas lainnya (neural network — pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kendali cerdas lainnya (neural network — pengantar dalam mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa</li>
    <li>Pokok tanpa pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali cerdas lainnya (neural network — pengantar, tanpa dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — kendali cerdas lainnya (neural network — pengantar; tanpa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali cerdas lainnya (neural network — pengantar, tanpa bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali cerdas lainnya (neural network — pengantar, tanpa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa diambil kasus yang memuat kendali cerdas lainnya (neural network — pengantar, lalu kendali cerdas lainnya (neural network — pengantar, tanpa dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali cerdas lainnya (neural network — pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali cerdas lainnya (neural network — pengantar, tanpa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa. Ruang subbab sebelumnya ("Mekanisme kendali cerdas lainnya (neural network — pengantar, tanpa langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kendali cerdas lainnya (neural network — pengantar, tanpa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kendali cerdas lainnya (neural network — pengantar, tanpa langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kendali cerdas lainnya (neural network — pengantar, tanpa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kendali cerdas lainnya (neural network — pengantar, tanpa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang kendali cerdas lainnya (neural network — pengantar, tanpa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali cerdas lainnya (neural network — pengantar, tanpa secara tepat dalam rangkaian mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kendali cerdas lainnya (neural network — pengantar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kendali cerdas lainnya (neural network — pengantar dalam mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa</li>
    <li>Pokok tanpa pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali cerdas lainnya (neural network — pengantar, tanpa dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Unsur istilah yang menyusunnya (kendali cerdas lainnya (neural network — pengantar; tanpa) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali cerdas lainnya (neural network — pengantar, tanpa bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali cerdas lainnya (neural network — pengantar, tanpa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa diambil kasus yang memuat kendali cerdas lainnya (neural network — pengantar, lalu kendali cerdas lainnya (neural network — pengantar, tanpa dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali cerdas lainnya (neural network — pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali cerdas lainnya (neural network — pengantar, tanpa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kendali cerdas lainnya (neural network — pengantar, tanpa") dan subbab berikutnya ("Sintesis sementara mengenai kendali cerdas lainnya (neural network — pengantar, tanpa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kendali cerdas lainnya (neural network — pengantar, tanpa" sebagai bekal masuk; tanpa bekal itu, kendali cerdas lainnya (neural network — pengantar, tanpa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kendali cerdas lainnya (neural network — pengantar, tanpa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai kendali cerdas lainnya (neural network — pengantar, tanpa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali cerdas lainnya (neural network — pengantar, tanpa secara tepat dalam rangkaian mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kendali cerdas lainnya (neural network — pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kendali cerdas lainnya (neural network — pengantar dalam mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa</li>
    <li>Pokok tanpa pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali cerdas lainnya (neural network — pengantar, tanpa dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Unsur istilah yang menyusunnya (kendali cerdas lainnya (neural network — pengantar; tanpa) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali cerdas lainnya (neural network — pengantar, tanpa bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali cerdas lainnya (neural network — pengantar, tanpa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa diambil kasus yang memuat kendali cerdas lainnya (neural network — pengantar, lalu kendali cerdas lainnya (neural network — pengantar, tanpa dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali cerdas lainnya (neural network — pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali cerdas lainnya (neural network — pengantar, tanpa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kendali cerdas lainnya (neural network — pengantar, tanpa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kendali cerdas lainnya (neural network — pengantar, tanpa" sebagai bekal masuk; tanpa bekal itu, kendali cerdas lainnya (neural network — pengantar, tanpa kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa untuk dipakai pada bab berikutnya, "Model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik kendali cerdas lainnya (neural network — pengantar, tanpa dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian pengantar kendali nonlinier dan modern: sistem nonlinier — dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar pengantar kendali nonlinier dan modern: sistem nonlinier —; Bukti, data, dan contoh pendukung pengantar kendali nonlinier dan modern: sistem nonlinier —; Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pengantar kendali nonlinier dan modern: sistem nonlinier — dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengantar kendali nonlinier — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pengantar kendali nonlinier dalam model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengantar kendali nonlinier dan modern: sistem nonlinier —, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (pengantar kendali nonlinier; modern: sistem nonlinier —) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — yang memuat pengantar kendali nonlinier: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada pengantar kendali nonlinier dan modern: sistem nonlinier — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengantar kendali nonlinier diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pengantar kendali nonlinier dan modern: sistem nonlinier — meletakkan bekal bagi seluruh rangkaian model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengantar kendali nonlinier — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok hubungan dasar pengantar kendali nonlinier pada subbab ini</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — pengantar kendali nonlinier; modern: sistem nonlinier — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —. Ruang subbab sebelumnya ("Pengertian pengantar kendali nonlinier dan modern: sistem nonlinier — dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pengantar kendali nonlinier dan modern: sistem nonlinier — dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pengantar kendali nonlinier dan modern: sistem nonlinier —, kekeliruan khas pembaca adalah tertukar antara pengantar kendali nonlinier dan modern: sistem nonlinier —, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —. Pada akhir subbab, pembaca sanggup membedakan pengantar kendali nonlinier dari modern: sistem nonlinier — dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pengantar kendali nonlinier pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengantar kendali nonlinier dan modern: sistem nonlinier —, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (pengantar kendali nonlinier; modern: sistem nonlinier —) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — yang memuat pengantar kendali nonlinier: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada pengantar kendali nonlinier dan modern: sistem nonlinier — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengantar kendali nonlinier diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pengantar kendali nonlinier dan modern: sistem nonlinier —") dan subbab berikutnya ("Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —. Pada akhir subbab, pembaca sanggup membedakan pengantar kendali nonlinier dari modern: sistem nonlinier — dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pengantar kendali nonlinier dalam model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — pengantar kendali nonlinier; modern: sistem nonlinier — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pengantar kendali nonlinier dan modern: sistem nonlinier —") dan subbab berikutnya ("Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pengantar kendali nonlinier dan modern: sistem nonlinier —, kekeliruan khas pembaca adalah tertukar antara pengantar kendali nonlinier dan modern: sistem nonlinier —, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengantar kendali nonlinier — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pengantar kendali nonlinier dalam model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengantar kendali nonlinier dan modern: sistem nonlinier —, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (pengantar kendali nonlinier; modern: sistem nonlinier —) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — yang memuat pengantar kendali nonlinier: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada pengantar kendali nonlinier dan modern: sistem nonlinier — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengantar kendali nonlinier diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengantar kendali nonlinier — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pengantar kendali nonlinier dalam model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengantar kendali nonlinier dan modern: sistem nonlinier — sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (pengantar kendali nonlinier; modern: sistem nonlinier —) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengantar kendali nonlinier dan modern: sistem nonlinier — diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengantar kendali nonlinier dan modern: sistem nonlinier — pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengantar kendali nonlinier dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada pengantar kendali nonlinier dan modern: sistem nonlinier —, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengantar kendali nonlinier yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengantar kendali nonlinier dan modern: sistem nonlinier — dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengantar kendali nonlinier dan modern: sistem nonlinier — sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pengantar kendali nonlinier dan modern: sistem nonlinier — rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengantar kendali nonlinier dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dalam model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengantar kendali nonlinier dan modern: sistem nonlinier —, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — pengantar kendali nonlinier; modern: sistem nonlinier — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier —. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — yang memuat pengantar kendali nonlinier: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada pengantar kendali nonlinier dan modern: sistem nonlinier — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengantar kendali nonlinier diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk pengantar kendali nonlinier dan modern: sistem nonlinier — untuk dipakai pada bab berikutnya, "Pendalaman: arah riset terbuka". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pendalaman: arah riset terbuka</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian arah riset terbuka dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung arah riset terbuka; Penerapan arah riset terbuka pada kasus nyata; Salah tafsir yang lazim mengenai arah riset terbuka. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: arah riset terbuka sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian arah riset terbuka dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian pendalaman: arah riset terbuka. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai arah riset terbuka — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian arah riset terbuka dalam pendalaman: arah riset terbuka</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: arah riset terbuka dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — arah riset terbuka — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: arah riset terbuka, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada arah riset terbuka bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal arah riset terbuka dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: arah riset terbuka diambil kasus yang memuat arah riset terbuka, lalu arah riset terbuka dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data arah riset terbuka dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga arah riset terbuka harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: arah riset terbuka dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, arah riset terbuka meletakkan bekal bagi seluruh rangkaian pendalaman: arah riset terbuka. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung arah riset terbuka", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: arah riset terbuka dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung arah riset terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian pendalaman: arah riset terbuka. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arah riset terbuka dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: arah riset terbuka</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung arah riset terbuka pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah arah riset terbuka, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — arah riset terbuka — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: arah riset terbuka, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks arah riset terbuka.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada arah riset terbuka, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: arah riset terbuka yang memuat arah riset terbuka: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada arah riset terbuka baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada arah riset terbuka diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada arah riset terbuka, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: arah riset terbuka. Ruang subbab sebelumnya ("Pengertian arah riset terbuka dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan arah riset terbuka pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian arah riset terbuka dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan arah riset terbuka pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan arah riset terbuka pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian pendalaman: arah riset terbuka. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok arah riset terbuka tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan arah riset terbuka pada kasus nyata dalam pendalaman: arah riset terbuka</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: arah riset terbuka dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Istilah penyusunnya — arah riset terbuka — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: arah riset terbuka. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada arah riset terbuka bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal arah riset terbuka dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: arah riset terbuka diambil kasus yang memuat arah riset terbuka, lalu arah riset terbuka dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data arah riset terbuka dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga arah riset terbuka harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: arah riset terbuka. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung arah riset terbuka") dan subbab berikutnya ("Salah tafsir yang lazim mengenai arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung arah riset terbuka" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai arah riset terbuka", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: arah riset terbuka dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada arah riset terbuka, kekeliruan khas pembaca adalah tertukar antara arah riset terbuka dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai arah riset terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian pendalaman: arah riset terbuka. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arah riset terbuka dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai arah riset terbuka dalam pendalaman: arah riset terbuka</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arah riset terbuka sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Istilah penyusunnya — arah riset terbuka — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: arah riset terbuka. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arah riset terbuka diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arah riset terbuka pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arah riset terbuka dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada arah riset terbuka, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arah riset terbuka yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arah riset terbuka dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: arah riset terbuka. Ruang subbab sebelumnya ("Penerapan arah riset terbuka pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan arah riset terbuka pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait arah riset terbuka", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arah riset terbuka sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada arah riset terbuka rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: arah riset terbuka. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait arah riset terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arah riset terbuka secara tepat dalam rangkaian pendalaman: arah riset terbuka. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok arah riset terbuka tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait arah riset terbuka dalam pendalaman: arah riset terbuka</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arah riset terbuka sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Pembaca dikenalkan pada kosakata pokoknya — arah riset terbuka — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: arah riset terbuka, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arah riset terbuka diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arah riset terbuka pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arah riset terbuka dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada arah riset terbuka, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arah riset terbuka yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arah riset terbuka dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: arah riset terbuka. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai arah riset terbuka") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai arah riset terbuka" sebagai bekal masuk; tanpa bekal itu, arah riset terbuka kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: arah riset terbuka untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arah riset terbuka sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian kapan kendali cerdas dipilih dan keterbatasannya dan kedudukannya dalam bab ini; Penerapan kapan kendali cerdas dipilih dan keterbatasannya pada kasus nyata; Batas keabsahan dan kegagalan model kapan kendali cerdas dipilih dan keterbatasannya; Salah tafsir yang lazim mengenai kapan kendali cerdas dipilih dan keterbatasannya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kapan kendali cerdas dipilih dan keterbatasannya dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kapan kendali cerdas dipilih dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kapan kendali cerdas dipilih dalam besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok keterbatasannya pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan kendali cerdas dipilih dan keterbatasannya, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (kapan kendali cerdas dipilih; keterbatasannya) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan kendali cerdas dipilih dan keterbatasannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan kendali cerdas dipilih dan keterbatasannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya yang memuat kapan kendali cerdas dipilih: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada kapan kendali cerdas dipilih dan keterbatasannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan kendali cerdas dipilih diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan kendali cerdas dipilih dan keterbatasannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya. Ruang subbab berikutnya ("Penerapan kapan kendali cerdas dipilih dan keterbatasannya pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kapan kendali cerdas dipilih dan keterbatasannya meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya. Ke depan, hasilnya diteruskan ke "Penerapan kapan kendali cerdas dipilih dan keterbatasannya pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan kapan kendali cerdas dipilih dan keterbatasannya pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan kendali cerdas dipilih tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kapan kendali cerdas dipilih dalam besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok keterbatasannya pada kasus nyata pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan kendali cerdas dipilih dan keterbatasannya dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — kapan kendali cerdas dipilih; keterbatasannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan kendali cerdas dipilih dan keterbatasannya bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan kendali cerdas dipilih dan keterbatasannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya diambil kasus yang memuat kapan kendali cerdas dipilih, lalu kapan kendali cerdas dipilih dan keterbatasannya dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan kendali cerdas dipilih dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan kendali cerdas dipilih dan keterbatasannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya. Ruang subbab sebelumnya ("Pengertian kapan kendali cerdas dipilih dan keterbatasannya dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kapan kendali cerdas dipilih dan keterbatasannya dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kapan kendali cerdas dipilih dan keterbatasannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kapan kendali cerdas dipilih dan keterbatasannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kapan kendali cerdas dipilih dan keterbatasannya, kekeliruan khas pembaca adalah tertukar antara kapan kendali cerdas dipilih dan keterbatasannya, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model kapan kendali cerdas dipilih dan keterbatasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan kendali cerdas dipilih — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok kegagalan model kapan kendali cerdas dipilih pada subbab ini</li>
    <li>Pokok keterbatasannya pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan kendali cerdas dipilih dan keterbatasannya, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Istilah penyusunnya — kapan kendali cerdas dipilih; keterbatasannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan kendali cerdas dipilih dan keterbatasannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan kendali cerdas dipilih dan keterbatasannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya yang memuat kapan kendali cerdas dipilih: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada kapan kendali cerdas dipilih dan keterbatasannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan kendali cerdas dipilih diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan kendali cerdas dipilih dan keterbatasannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan kapan kendali cerdas dipilih dan keterbatasannya pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kapan kendali cerdas dipilih dan keterbatasannya pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kapan kendali cerdas dipilih dan keterbatasannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kapan kendali cerdas dipilih dan keterbatasannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai kapan kendali cerdas dipilih dan keterbatasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan kendali cerdas dipilih — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kapan kendali cerdas dipilih dalam besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok keterbatasannya pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan kendali cerdas dipilih dan keterbatasannya dipahami mengikuti pakem kelompok Teori Sistem Kendali — PID menggabungkan koreksi kini, lampau, dan antisipasi. Pembaca dikenalkan pada kosakata pokoknya — kapan kendali cerdas dipilih; keterbatasannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan kendali cerdas dipilih dan keterbatasannya bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan kendali cerdas dipilih dan keterbatasannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya diambil kasus yang memuat kapan kendali cerdas dipilih, lalu kapan kendali cerdas dipilih dan keterbatasannya dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan kendali cerdas dipilih dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan kendali cerdas dipilih dan keterbatasannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kapan kendali cerdas dipilih dan keterbatasannya") dan subbab berikutnya ("Pertanyaan terbuka terkait kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kapan kendali cerdas dipilih dan keterbatasannya" sebagai bekal masuk; tanpa bekal itu, kapan kendali cerdas dipilih dan keterbatasannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kapan kendali cerdas dipilih dan keterbatasannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kapan kendali cerdas dipilih dan keterbatasannya, kekeliruan khas pembaca adalah tertukar antara kapan kendali cerdas dipilih dan keterbatasannya, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait kapan kendali cerdas dipilih dan keterbatasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan kendali cerdas dipilih tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kapan kendali cerdas dipilih dalam besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok keterbatasannya pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan kendali cerdas dipilih dan keterbatasannya, dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — kapan kendali cerdas dipilih; keterbatasannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan kendali cerdas dipilih dan keterbatasannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan kendali cerdas dipilih dan keterbatasannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya yang memuat kapan kendali cerdas dipilih: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada kapan kendali cerdas dipilih dan keterbatasannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan kendali cerdas dipilih diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan kendali cerdas dipilih dan keterbatasannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kapan kendali cerdas dipilih dan keterbatasannya") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kapan kendali cerdas dipilih dan keterbatasannya" sebagai bekal masuk; tanpa bekal itu, kapan kendali cerdas dipilih dan keterbatasannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kapan kendali cerdas dipilih dan keterbatasannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang kapan kendali cerdas dipilih dan keterbatasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan kendali cerdas dipilih dan keterbatasannya secara tepat dalam rangkaian besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan kendali cerdas dipilih — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kapan kendali cerdas dipilih dalam besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya</li>
    <li>Pokok keterbatasannya pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan kendali cerdas dipilih dan keterbatasannya dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (kapan kendali cerdas dipilih; keterbatasannya) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan kendali cerdas dipilih dan keterbatasannya bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan kendali cerdas dipilih dan keterbatasannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya diambil kasus yang memuat kapan kendali cerdas dipilih, lalu kapan kendali cerdas dipilih dan keterbatasannya dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan kendali cerdas dipilih dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan kendali cerdas dipilih dan keterbatasannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kapan kendali cerdas dipilih dan keterbatasannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kapan kendali cerdas dipilih dan keterbatasannya" sebagai bekal masuk; tanpa bekal itu, kapan kendali cerdas dipilih dan keterbatasannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya untuk dipakai pada bab berikutnya, "Mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada kapan kendali cerdas dipilih dan keterbatasannya dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian pengantar kendali nonlinier dan modern: sistem nonlinier — dan kedudukannya dalam bab ini; Mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah; Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata; Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier — sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pengantar kendali nonlinier dan modern: sistem nonlinier — dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —. Pada akhir subbab, pembaca sanggup membedakan pengantar kendali nonlinier dari modern: sistem nonlinier — dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pengantar kendali nonlinier dalam mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (pengantar kendali nonlinier; modern: sistem nonlinier —) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pengantar kendali nonlinier dan modern: sistem nonlinier — meletakkan bekal bagi seluruh rangkaian mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —. Ke depan, hasilnya diteruskan ke "Mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengantar kendali nonlinier dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pengantar kendali nonlinier dalam mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (pengantar kendali nonlinier; modern: sistem nonlinier —) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian pengantar kendali nonlinier dan modern: sistem nonlinier — dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pengantar kendali nonlinier dan modern: sistem nonlinier — dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pengantar kendali nonlinier dan modern: sistem nonlinier —, kekeliruan khas pembaca adalah tertukar antara pengantar kendali nonlinier dan modern: sistem nonlinier —, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —. Pada akhir subbab, pembaca sanggup membedakan pengantar kendali nonlinier dari modern: sistem nonlinier — dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pengantar kendali nonlinier dalam mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada kasus nyata pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengantar kendali nonlinier dan modern: sistem nonlinier — sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (pengantar kendali nonlinier; modern: sistem nonlinier —) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengantar kendali nonlinier dan modern: sistem nonlinier — diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengantar kendali nonlinier dan modern: sistem nonlinier — pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengantar kendali nonlinier dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada pengantar kendali nonlinier dan modern: sistem nonlinier —, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengantar kendali nonlinier yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengantar kendali nonlinier dan modern: sistem nonlinier — dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —. Ruang subbab sebelumnya ("Mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pengantar kendali nonlinier dan modern: sistem nonlinier — langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengantar kendali nonlinier dan modern: sistem nonlinier — sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pengantar kendali nonlinier dan modern: sistem nonlinier — rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pengantar kendali nonlinier tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pengantar kendali nonlinier dalam mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengantar kendali nonlinier dan modern: sistem nonlinier — sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — pengantar kendali nonlinier; modern: sistem nonlinier — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengantar kendali nonlinier dan modern: sistem nonlinier — diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengantar kendali nonlinier dan modern: sistem nonlinier — pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengantar kendali nonlinier dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada pengantar kendali nonlinier dan modern: sistem nonlinier —, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengantar kendali nonlinier yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengantar kendali nonlinier dan modern: sistem nonlinier — dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —. Ruang subbab sebelumnya ("Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan pengantar kendali nonlinier dan modern: sistem nonlinier — pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengantar kendali nonlinier dan modern: sistem nonlinier — sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pengantar kendali nonlinier tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pengantar kendali nonlinier dalam mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengantar kendali nonlinier dan modern: sistem nonlinier — sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — pengantar kendali nonlinier; modern: sistem nonlinier — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengantar kendali nonlinier dan modern: sistem nonlinier — diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengantar kendali nonlinier dan modern: sistem nonlinier — pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengantar kendali nonlinier dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada pengantar kendali nonlinier dan modern: sistem nonlinier —, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengantar kendali nonlinier yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengantar kendali nonlinier dan modern: sistem nonlinier — dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dan modern: sistem nonlinier —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengantar kendali nonlinier dan modern: sistem nonlinier — sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pengantar kendali nonlinier dan modern: sistem nonlinier — rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem galat tunak ditentukan tipe sistem dan bentuk masukan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dan modern: sistem nonlinier —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengantar kendali nonlinier dan modern: sistem nonlinier — secara tepat dalam rangkaian mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pengantar kendali nonlinier tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pengantar kendali nonlinier dalam mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —</li>
    <li>Pokok modern: sistem nonlinier — pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengantar kendali nonlinier dan modern: sistem nonlinier — dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — pengantar kendali nonlinier; modern: sistem nonlinier — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier —. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengantar kendali nonlinier dan modern: sistem nonlinier — bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengantar kendali nonlinier dan modern: sistem nonlinier — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier — diambil kasus yang memuat pengantar kendali nonlinier, lalu pengantar kendali nonlinier dan modern: sistem nonlinier — dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengantar kendali nonlinier dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengantar kendali nonlinier dan modern: sistem nonlinier — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pengantar kendali nonlinier dan modern: sistem nonlinier —" sebagai bekal masuk; tanpa bekal itu, pengantar kendali nonlinier dan modern: sistem nonlinier — kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier — untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik pengantar kendali nonlinier dan modern: sistem nonlinier — dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian kendali prediktif model (MPC) — konsep prediksi berbasis model dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar kendali prediktif model (MPC) — konsep prediksi berbasis model; Mekanisme kendali prediktif model (MPC) — konsep prediksi berbasis model langkah demi langkah; Pertanyaan terbuka terkait kendali prediktif model (MPC) — konsep prediksi berbasis model. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kendali prediktif model (MPC) — konsep prediksi berbasis model dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali prediktif model (MPC) — konsep prediksi berbasis model secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kendali prediktif model (MPC) — konsep prediksi berbasis model — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kendali prediktif model (MPC) — konsep prediksi berbasis model dalam sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kendali prediktif model (MPC) — konsep prediksi berbasis model sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kendali prediktif model (MPC) — konsep prediksi berbasis model) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kendali prediktif model (MPC) — konsep prediksi berbasis model diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kendali prediktif model (MPC) — konsep prediksi berbasis model pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kendali prediktif model (MPC) — konsep prediksi berbasis model dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada kendali prediktif model (MPC) — konsep prediksi berbasis model, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kendali prediktif model (MPC) — konsep prediksi berbasis model yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kendali prediktif model (MPC) — konsep prediksi berbasis model dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar kendali prediktif model (MPC) — konsep prediksi berbasis model") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kendali prediktif model (MPC) — konsep prediksi berbasis model meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar kendali prediktif model (MPC) — konsep prediksi berbasis model", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kendali prediktif model (MPC) — konsep prediksi berbasis model sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar kendali prediktif model (MPC) — konsep prediksi berbasis model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali prediktif model (MPC) — konsep prediksi berbasis model secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kendali prediktif model (MPC) — konsep prediksi berbasis model — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model</li>
    <li>Pokok hubungan dasar kendali prediktif model (MPC) — konsep prediksi berbasis model pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kendali prediktif model (MPC) — konsep prediksi berbasis model, dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kendali prediktif model (MPC) — konsep prediksi berbasis model) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kendali prediktif model (MPC) — konsep prediksi berbasis model.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kendali prediktif model (MPC) — konsep prediksi berbasis model, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model yang memuat kendali prediktif model (MPC) — konsep prediksi berbasis model: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada kendali prediktif model (MPC) — konsep prediksi berbasis model baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kendali prediktif model (MPC) — konsep prediksi berbasis model diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kendali prediktif model (MPC) — konsep prediksi berbasis model, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model. Ruang subbab sebelumnya ("Pengertian kendali prediktif model (MPC) — konsep prediksi berbasis model dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme kendali prediktif model (MPC) — konsep prediksi berbasis model langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kendali prediktif model (MPC) — konsep prediksi berbasis model dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kendali prediktif model (MPC) — konsep prediksi berbasis model kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme kendali prediktif model (MPC) — konsep prediksi berbasis model langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kendali prediktif model (MPC) — konsep prediksi berbasis model ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PID menggabungkan koreksi kini, lampau, dan antisipasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme kendali prediktif model (MPC) — konsep prediksi berbasis model langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali prediktif model (MPC) — konsep prediksi berbasis model secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model. Pada akhir subbab, pembaca sanggup membedakan kendali prediktif model (MPC) — konsep prediksi berbasis model dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kendali prediktif model (MPC) — konsep prediksi berbasis model langkah demi langkah dalam sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali prediktif model (MPC) — konsep prediksi berbasis model dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (kendali prediktif model (MPC) — konsep prediksi berbasis model) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali prediktif model (MPC) — konsep prediksi berbasis model bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali prediktif model (MPC) — konsep prediksi berbasis model dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model diambil kasus yang memuat kendali prediktif model (MPC) — konsep prediksi berbasis model, lalu kendali prediktif model (MPC) — konsep prediksi berbasis model dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali prediktif model (MPC) — konsep prediksi berbasis model dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali prediktif model (MPC) — konsep prediksi berbasis model harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kendali prediktif model (MPC) — konsep prediksi berbasis model") dan subbab berikutnya ("Pertanyaan terbuka terkait kendali prediktif model (MPC) — konsep prediksi berbasis model") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kendali prediktif model (MPC) — konsep prediksi berbasis model" sebagai bekal masuk; tanpa bekal itu, kendali prediktif model (MPC) — konsep prediksi berbasis model kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kendali prediktif model (MPC) — konsep prediksi berbasis model", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kendali prediktif model (MPC) — konsep prediksi berbasis model, kekeliruan khas pembaca adalah tertukar antara kendali prediktif model (MPC) — konsep prediksi berbasis model dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait kendali prediktif model (MPC) — konsep prediksi berbasis model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali prediktif model (MPC) — konsep prediksi berbasis model secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kendali prediktif model (MPC) — konsep prediksi berbasis model dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kendali prediktif model (MPC) — konsep prediksi berbasis model dalam sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kendali prediktif model (MPC) — konsep prediksi berbasis model, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — kendali prediktif model (MPC) — konsep prediksi berbasis model — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kendali prediktif model (MPC) — konsep prediksi berbasis model.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kendali prediktif model (MPC) — konsep prediksi berbasis model, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model yang memuat kendali prediktif model (MPC) — konsep prediksi berbasis model: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada kendali prediktif model (MPC) — konsep prediksi berbasis model baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kendali prediktif model (MPC) — konsep prediksi berbasis model diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kendali prediktif model (MPC) — konsep prediksi berbasis model, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model. Ruang subbab sebelumnya ("Mekanisme kendali prediktif model (MPC) — konsep prediksi berbasis model langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kendali prediktif model (MPC) — konsep prediksi berbasis model langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kendali prediktif model (MPC) — konsep prediksi berbasis model kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali prediktif model (MPC) — konsep prediksi berbasis model secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kendali prediktif model (MPC) — konsep prediksi berbasis model — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model dalam sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kendali prediktif model (MPC) — konsep prediksi berbasis model dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — kendali prediktif model (MPC) — konsep prediksi berbasis model — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kendali prediktif model (MPC) — konsep prediksi berbasis model bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kendali prediktif model (MPC) — konsep prediksi berbasis model dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model diambil kasus yang memuat kendali prediktif model (MPC) — konsep prediksi berbasis model, lalu kendali prediktif model (MPC) — konsep prediksi berbasis model dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kendali prediktif model (MPC) — konsep prediksi berbasis model dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kendali prediktif model (MPC) — konsep prediksi berbasis model harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kendali prediktif model (MPC) — konsep prediksi berbasis model") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kendali prediktif model (MPC) — konsep prediksi berbasis model") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kendali prediktif model (MPC) — konsep prediksi berbasis model" sebagai bekal masuk; tanpa bekal itu, kendali prediktif model (MPC) — konsep prediksi berbasis model kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kendali prediktif model (MPC) — konsep prediksi berbasis model", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan kendali prediktif model (MPC) — konsep prediksi berbasis model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kendali prediktif model (MPC) — konsep prediksi berbasis model secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kendali prediktif model (MPC) — konsep prediksi berbasis model dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kendali prediktif model (MPC) — konsep prediksi berbasis model dalam sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kendali prediktif model (MPC) — konsep prediksi berbasis model sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (kendali prediktif model (MPC) — konsep prediksi berbasis model) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kendali prediktif model (MPC) — konsep prediksi berbasis model diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kendali prediktif model (MPC) — konsep prediksi berbasis model pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kendali prediktif model (MPC) — konsep prediksi berbasis model dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada kendali prediktif model (MPC) — konsep prediksi berbasis model, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kendali prediktif model (MPC) — konsep prediksi berbasis model yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kendali prediktif model (MPC) — konsep prediksi berbasis model dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model" sebagai bekal masuk; tanpa bekal itu, kendali prediktif model (MPC) — konsep prediksi berbasis model kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kendali prediktif model (MPC) — konsep prediksi berbasis model sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kendali prediktif model (MPC) — konsep prediksi berbasis model rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang kendali prediktif model (MPC) — konsep prediksi berbasis model. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem root locus Evans (1948): jejak kutub saat gain berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — PID menggabungkan koreksi kini, lampau, dan antisipasi. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Teori Sistem Kendali. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
