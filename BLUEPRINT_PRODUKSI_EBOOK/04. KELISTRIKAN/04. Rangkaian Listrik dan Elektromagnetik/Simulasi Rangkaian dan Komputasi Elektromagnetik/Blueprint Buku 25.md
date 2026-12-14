<h1>Komputasi Elektromagnetik: Metoda MoM dan FEM</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> Method of Moments (MoM); Finite Element Method (FEM); mesh generation; boundary conditions; aplikasi scattering dan antenna. TIDAK membahas FDTD (dibahas di Buku 28, rumpun Simulasi Rangkaian dan Komputasi Elektromagnetik)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem model perangkat SPICE tersedia langsung dari pustaka pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kopling FDTD-SPICE menangani elemen nonlinear); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: komputasi Elektromagnetik: Metoda MoM dan FEM untuk dipakai pada bab berikutnya, "Mekanisme di balik aplikasi scattering dan antenna". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Mekanisme di balik aplikasi scattering dan antenna</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi scattering dan antenna; Mekanisme aplikasi scattering dan antenna langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi scattering dan antenna. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik aplikasi scattering dan antenna sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian mekanisme di balik aplikasi scattering dan antenna. Pada akhir subbab, pembaca sanggup membedakan aplikasi scattering dari antenna dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aplikasi scattering dan antenna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi scattering dalam mekanisme di balik aplikasi scattering dan antenna</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi scattering dan antenna sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (aplikasi scattering; antenna) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi scattering dan antenna umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi scattering dan antenna diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi scattering dan antenna pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi scattering dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada aplikasi scattering dan antenna, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi scattering yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi scattering dan antenna dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi scattering dan antenna. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi scattering dan antenna meletakkan bekal bagi seluruh rangkaian mekanisme di balik aplikasi scattering dan antenna. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi scattering dan antenna sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian mekanisme di balik aplikasi scattering dan antenna. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi scattering dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik aplikasi scattering dan antenna</li>
    <li>Pokok hubungan dasar aplikasi scattering pada subbab ini</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi scattering dan antenna dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (aplikasi scattering; antenna) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi scattering dan antenna umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi scattering dan antenna bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi scattering dan antenna dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi scattering dan antenna diambil kasus yang memuat aplikasi scattering, lalu aplikasi scattering dan antenna dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi scattering dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi scattering dan antenna harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi scattering dan antenna. Ruang subbab sebelumnya ("Pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi scattering dan antenna langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi scattering dan antenna langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi scattering dan antenna dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi scattering dan antenna, kekeliruan khas pembaca adalah tertukar antara aplikasi scattering dan antenna, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi scattering dan antenna langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian mekanisme di balik aplikasi scattering dan antenna. Pada akhir subbab, pembaca sanggup membedakan aplikasi scattering dari antenna dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aplikasi scattering dan antenna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi scattering dalam mekanisme di balik aplikasi scattering dan antenna</li>
    <li>Pokok antenna langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi scattering dan antenna, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi scattering; antenna — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi scattering dan antenna, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi scattering dan antenna.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi scattering dan antenna, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi scattering dan antenna yang memuat aplikasi scattering: diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada aplikasi scattering dan antenna baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi scattering diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi scattering dan antenna, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi scattering dan antenna. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi scattering dan antenna") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi scattering dan antenna" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi scattering dan antenna ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kopling FDTD-SPICE menangani elemen nonlinear); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian mekanisme di balik aplikasi scattering dan antenna. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi scattering tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik aplikasi scattering dan antenna</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi scattering pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi scattering dan antenna sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi scattering; antenna — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi scattering dan antenna, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi scattering dan antenna diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi scattering dan antenna pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi scattering dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada aplikasi scattering dan antenna, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi scattering yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi scattering dan antenna dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi scattering dan antenna. Ruang subbab sebelumnya ("Mekanisme aplikasi scattering dan antenna langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi scattering dan antenna langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi scattering dan antenna sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian mekanisme di balik aplikasi scattering dan antenna. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi scattering dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi scattering dalam mekanisme di balik aplikasi scattering dan antenna</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi scattering dan antenna, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — aplikasi scattering; antenna — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi scattering dan antenna, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi scattering dan antenna.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi scattering dan antenna, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi scattering dan antenna yang memuat aplikasi scattering: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada aplikasi scattering dan antenna baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi scattering diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi scattering dan antenna, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aplikasi scattering dan antenna dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi scattering dan antenna" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik aplikasi scattering dan antenna untuk dipakai pada bab berikutnya, "Studi kasus: aplikasi scattering dan antenna pada sistem nyata". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Studi kasus: aplikasi scattering dan antenna pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi scattering dan antenna; Batas keabsahan dan kegagalan model aplikasi scattering dan antenna; Salah tafsir yang lazim mengenai aplikasi scattering dan antenna. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi scattering dan antenna pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian studi kasus: aplikasi scattering dan antenna pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi scattering — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi scattering dalam studi kasus: aplikasi scattering dan antenna pada sistem nyata</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi scattering dan antenna dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi scattering; antenna — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi scattering dan antenna pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi scattering dan antenna bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi scattering dan antenna dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi scattering dan antenna pada sistem nyata diambil kasus yang memuat aplikasi scattering, lalu aplikasi scattering dan antenna dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi scattering dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi scattering dan antenna harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi scattering dan antenna pada sistem nyata. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi scattering dan antenna meletakkan bekal bagi seluruh rangkaian studi kasus: aplikasi scattering dan antenna pada sistem nyata. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi scattering dan antenna pada sistem nyata dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian studi kasus: aplikasi scattering dan antenna pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi scattering dari antenna dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi scattering dan antenna pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: aplikasi scattering dan antenna pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi scattering pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi scattering dan antenna sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — aplikasi scattering; antenna — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi scattering dan antenna pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi scattering dan antenna diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi scattering dan antenna pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi scattering dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada aplikasi scattering dan antenna, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi scattering yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi scattering dan antenna dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi scattering dan antenna pada sistem nyata. Ruang subbab sebelumnya ("Pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi scattering dan antenna sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian studi kasus: aplikasi scattering dan antenna pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi scattering dari antenna dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi scattering dan antenna pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: aplikasi scattering dan antenna pada sistem nyata</li>
    <li>Pokok kegagalan model aplikasi scattering pada subbab ini</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi scattering dan antenna dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (aplikasi scattering; antenna) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi scattering dan antenna pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi scattering dan antenna bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi scattering dan antenna dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi scattering dan antenna pada sistem nyata diambil kasus yang memuat aplikasi scattering, lalu aplikasi scattering dan antenna dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi scattering dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi scattering dan antenna harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi scattering dan antenna pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi scattering dan antenna") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi scattering dan antenna" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi scattering dan antenna pada sistem nyata dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian studi kasus: aplikasi scattering dan antenna pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi scattering tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi scattering dalam studi kasus: aplikasi scattering dan antenna pada sistem nyata</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi scattering dan antenna, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (aplikasi scattering; antenna) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi scattering dan antenna pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi scattering dan antenna.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi scattering dan antenna, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi scattering dan antenna pada sistem nyata yang memuat aplikasi scattering: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada aplikasi scattering dan antenna baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi scattering diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi scattering dan antenna, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi scattering dan antenna pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi scattering dan antenna") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi scattering dan antenna" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi scattering dan antenna ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (model perangkat SPICE tersedia langsung dari pustaka); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian studi kasus: aplikasi scattering dan antenna pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi scattering — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi scattering dalam studi kasus: aplikasi scattering dan antenna pada sistem nyata</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi scattering dan antenna, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi scattering; antenna — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi scattering dan antenna pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi scattering dan antenna.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi scattering dan antenna, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi scattering dan antenna pada sistem nyata yang memuat aplikasi scattering: diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada aplikasi scattering dan antenna baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi scattering diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi scattering dan antenna, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi scattering dan antenna pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi scattering dan antenna") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi scattering dan antenna" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian studi kasus: aplikasi scattering dan antenna pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi scattering dari antenna dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi scattering dan antenna pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi scattering dalam studi kasus: aplikasi scattering dan antenna pada sistem nyata</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi scattering dan antenna, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — aplikasi scattering; antenna — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi scattering dan antenna pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi scattering dan antenna.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi scattering dan antenna, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi scattering dan antenna pada sistem nyata yang memuat aplikasi scattering: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada aplikasi scattering dan antenna baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi scattering diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi scattering dan antenna, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi scattering dan antenna pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi scattering dan antenna" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aplikasi scattering dan antenna pada sistem nyata untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan method of Moments (MoM)". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Contoh penerapan gagasan method of Moments (MoM)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian method of Moments (MoM) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar method of Moments (MoM); Mekanisme method of Moments (MoM) langkah demi langkah; Batas keabsahan dan kegagalan model method of Moments (MoM). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan method of Moments (MoM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian method of Moments (MoM) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian contoh penerapan gagasan method of Moments (MoM). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai method of Moments (MoM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian method of Moments (MoM) dalam contoh penerapan gagasan method of Moments (MoM)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: method of Moments (MoM) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (method of Moments (MoM)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan method of Moments (MoM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada method of Moments (MoM) bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal method of Moments (MoM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan method of Moments (MoM) diambil kasus yang memuat method of Moments (MoM), lalu method of Moments (MoM) dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data method of Moments (MoM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga method of Moments (MoM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan method of Moments (MoM). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, method of Moments (MoM) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan method of Moments (MoM). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan method of Moments (MoM) dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian contoh penerapan gagasan method of Moments (MoM). Pada akhir subbab, pembaca sanggup membedakan method of Moments (MoM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan method of Moments (MoM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan method of Moments (MoM)</li>
    <li>Pokok hubungan dasar method of Moments (MoM) pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: method of Moments (MoM) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (method of Moments (MoM)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan method of Moments (MoM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada method of Moments (MoM) bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal method of Moments (MoM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan method of Moments (MoM) diambil kasus yang memuat method of Moments (MoM), lalu method of Moments (MoM) dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data method of Moments (MoM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga method of Moments (MoM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan method of Moments (MoM). Ruang subbab sebelumnya ("Pengertian method of Moments (MoM) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme method of Moments (MoM) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian method of Moments (MoM) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme method of Moments (MoM) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan method of Moments (MoM) dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada method of Moments (MoM), kekeliruan khas pembaca adalah tertukar antara method of Moments (MoM) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme method of Moments (MoM) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian contoh penerapan gagasan method of Moments (MoM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok method of Moments (MoM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme method of Moments (MoM) langkah demi langkah dalam contoh penerapan gagasan method of Moments (MoM)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti method of Moments (MoM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (method of Moments (MoM)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan method of Moments (MoM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur method of Moments (MoM) diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi method of Moments (MoM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus method of Moments (MoM) dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada method of Moments (MoM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data method of Moments (MoM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang method of Moments (MoM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan method of Moments (MoM). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar method of Moments (MoM)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar method of Moments (MoM)" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil method of Moments (MoM) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada method of Moments (MoM) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan method of Moments (MoM). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian contoh penerapan gagasan method of Moments (MoM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil method of Moments (MoM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan method of Moments (MoM)</li>
    <li>Pokok kegagalan model method of Moments (MoM) pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti method of Moments (MoM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — method of Moments (MoM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan method of Moments (MoM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur method of Moments (MoM) diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi method of Moments (MoM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus method of Moments (MoM) dari awal sampai akhir: rumusan soal, penerapan pakem model perangkat SPICE tersedia langsung dari pustaka pada method of Moments (MoM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data method of Moments (MoM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang method of Moments (MoM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan method of Moments (MoM). Ruang subbab sebelumnya ("Mekanisme method of Moments (MoM) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme method of Moments (MoM) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil method of Moments (MoM) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian contoh penerapan gagasan method of Moments (MoM). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai method of Moments (MoM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait method of Moments (MoM) dalam contoh penerapan gagasan method of Moments (MoM)</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti method of Moments (MoM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — method of Moments (MoM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan method of Moments (MoM), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur method of Moments (MoM) diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi method of Moments (MoM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus method of Moments (MoM) dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada method of Moments (MoM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data method of Moments (MoM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang method of Moments (MoM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan method of Moments (MoM). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model method of Moments (MoM)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model method of Moments (MoM)" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil method of Moments (MoM) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian contoh penerapan gagasan method of Moments (MoM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok method of Moments (MoM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam method of Moments (MoM) dalam contoh penerapan gagasan method of Moments (MoM)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti method of Moments (MoM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (method of Moments (MoM)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan method of Moments (MoM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur method of Moments (MoM) diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi method of Moments (MoM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus method of Moments (MoM) dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada method of Moments (MoM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data method of Moments (MoM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang method of Moments (MoM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan method of Moments (MoM). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait method of Moments (MoM)" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan method of Moments (MoM) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai method of Moments (MoM)". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil method of Moments (MoM) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bukti dan data mengenai method of Moments (MoM)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian method of Moments (MoM) dan kedudukannya dalam bab ini; Penerapan method of Moments (MoM) pada kasus nyata; Batas keabsahan dan kegagalan model method of Moments (MoM); Pertanyaan terbuka terkait method of Moments (MoM). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai method of Moments (MoM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian method of Moments (MoM) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian bukti dan data mengenai method of Moments (MoM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil method of Moments (MoM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian method of Moments (MoM) dalam bukti dan data mengenai method of Moments (MoM)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti method of Moments (MoM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (method of Moments (MoM)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai method of Moments (MoM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur method of Moments (MoM) diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi method of Moments (MoM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus method of Moments (MoM) dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada method of Moments (MoM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data method of Moments (MoM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang method of Moments (MoM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai method of Moments (MoM). Ruang subbab berikutnya ("Penerapan method of Moments (MoM) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, method of Moments (MoM) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai method of Moments (MoM). Ke depan, hasilnya diteruskan ke "Penerapan method of Moments (MoM) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil method of Moments (MoM) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan method of Moments (MoM) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian bukti dan data mengenai method of Moments (MoM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok method of Moments (MoM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan method of Moments (MoM) pada kasus nyata dalam bukti dan data mengenai method of Moments (MoM)</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah method of Moments (MoM), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (method of Moments (MoM)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai method of Moments (MoM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks method of Moments (MoM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada method of Moments (MoM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai method of Moments (MoM) yang memuat method of Moments (MoM): diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada method of Moments (MoM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada method of Moments (MoM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada method of Moments (MoM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai method of Moments (MoM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian method of Moments (MoM) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian method of Moments (MoM) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada method of Moments (MoM) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (model perangkat SPICE tersedia langsung dari pustaka); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian bukti dan data mengenai method of Moments (MoM). Pada akhir subbab, pembaca sanggup membedakan method of Moments (MoM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai method of Moments (MoM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai method of Moments (MoM)</li>
    <li>Pokok kegagalan model method of Moments (MoM) pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti method of Moments (MoM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — method of Moments (MoM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai method of Moments (MoM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur method of Moments (MoM) diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi method of Moments (MoM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus method of Moments (MoM) dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada method of Moments (MoM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data method of Moments (MoM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang method of Moments (MoM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai method of Moments (MoM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan method of Moments (MoM) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan method of Moments (MoM) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil method of Moments (MoM) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian bukti dan data mengenai method of Moments (MoM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok method of Moments (MoM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait method of Moments (MoM) dalam bukti dan data mengenai method of Moments (MoM)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti method of Moments (MoM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — method of Moments (MoM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai method of Moments (MoM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur method of Moments (MoM) diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi method of Moments (MoM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus method of Moments (MoM) dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada method of Moments (MoM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data method of Moments (MoM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang method of Moments (MoM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai method of Moments (MoM). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model method of Moments (MoM)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model method of Moments (MoM)" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil method of Moments (MoM) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian bukti dan data mengenai method of Moments (MoM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok method of Moments (MoM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang method of Moments (MoM) dalam bukti dan data mengenai method of Moments (MoM)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti method of Moments (MoM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (method of Moments (MoM)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai method of Moments (MoM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur method of Moments (MoM) diringkas oleh pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi method of Moments (MoM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus method of Moments (MoM) dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada method of Moments (MoM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data method of Moments (MoM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang method of Moments (MoM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai method of Moments (MoM). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait method of Moments (MoM)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait method of Moments (MoM)" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil method of Moments (MoM) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian bukti dan data mengenai method of Moments (MoM). Pada akhir subbab, pembaca sanggup membedakan method of Moments (MoM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai method of Moments (MoM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan method of Moments (MoM) dalam bukti dan data mengenai method of Moments (MoM)</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: method of Moments (MoM) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Unsur istilah yang menyusunnya (method of Moments (MoM)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai method of Moments (MoM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada method of Moments (MoM) bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal method of Moments (MoM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai method of Moments (MoM) diambil kasus yang memuat method of Moments (MoM), lalu method of Moments (MoM) dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data method of Moments (MoM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga method of Moments (MoM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai method of Moments (MoM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang method of Moments (MoM)" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai method of Moments (MoM) untuk dipakai pada bab berikutnya, "Studi kasus: boundary conditions pada sistem nyata". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai method of Moments (MoM) dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada method of Moments (MoM), kekeliruan khas pembaca adalah tertukar antara method of Moments (MoM) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Studi kasus: boundary conditions pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian boundary conditions dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar boundary conditions; Penerapan boundary conditions pada kasus nyata; Pertanyaan terbuka terkait boundary conditions. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: boundary conditions pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian boundary conditions dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian studi kasus: boundary conditions pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai boundary conditions — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian boundary conditions dalam studi kasus: boundary conditions pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti boundary conditions sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — boundary conditions — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: boundary conditions pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur boundary conditions diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi boundary conditions pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus boundary conditions dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada boundary conditions, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data boundary conditions yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang boundary conditions dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: boundary conditions pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, boundary conditions meletakkan bekal bagi seluruh rangkaian studi kasus: boundary conditions pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil boundary conditions sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian studi kasus: boundary conditions pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai boundary conditions — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: boundary conditions pada sistem nyata</li>
    <li>Pokok hubungan dasar boundary conditions pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boundary conditions dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (boundary conditions) diurai lebih dulu, sebab kekeliruan pada studi kasus: boundary conditions pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boundary conditions bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boundary conditions dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: boundary conditions pada sistem nyata diambil kasus yang memuat boundary conditions, lalu boundary conditions dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boundary conditions dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boundary conditions harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: boundary conditions pada sistem nyata. Ruang subbab sebelumnya ("Pengertian boundary conditions dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan boundary conditions pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian boundary conditions dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan boundary conditions pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan studi kasus: boundary conditions pada sistem nyata dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada boundary conditions, kekeliruan khas pembaca adalah tertukar antara boundary conditions dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan boundary conditions pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian studi kasus: boundary conditions pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok boundary conditions tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan boundary conditions pada kasus nyata dalam studi kasus: boundary conditions pada sistem nyata</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boundary conditions dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — boundary conditions — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: boundary conditions pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boundary conditions bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boundary conditions dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: boundary conditions pada sistem nyata diambil kasus yang memuat boundary conditions, lalu boundary conditions dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boundary conditions dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boundary conditions harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: boundary conditions pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar boundary conditions") dan subbab berikutnya ("Pertanyaan terbuka terkait boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan studi kasus: boundary conditions pada sistem nyata dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada boundary conditions, kekeliruan khas pembaca adalah tertukar antara boundary conditions dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian studi kasus: boundary conditions pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boundary conditions dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait boundary conditions dalam studi kasus: boundary conditions pada sistem nyata</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti boundary conditions sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (boundary conditions) diurai lebih dulu, sebab kekeliruan pada studi kasus: boundary conditions pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur boundary conditions diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi boundary conditions pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus boundary conditions dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada boundary conditions, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data boundary conditions yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang boundary conditions dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: boundary conditions pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan boundary conditions pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan boundary conditions pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil boundary conditions sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian studi kasus: boundary conditions pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok boundary conditions tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan boundary conditions dalam studi kasus: boundary conditions pada sistem nyata</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boundary conditions, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — boundary conditions — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: boundary conditions pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boundary conditions.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boundary conditions, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: boundary conditions pada sistem nyata yang memuat boundary conditions: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada boundary conditions baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boundary conditions diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boundary conditions, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: boundary conditions pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait boundary conditions") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada boundary conditions ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SPICE menganalisis DC, AC, dan transien rangkaian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian studi kasus: boundary conditions pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boundary conditions dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam boundary conditions dalam studi kasus: boundary conditions pada sistem nyata</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boundary conditions, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — boundary conditions — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: boundary conditions pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boundary conditions.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boundary conditions, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: boundary conditions pada sistem nyata yang memuat boundary conditions: diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada boundary conditions baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boundary conditions diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boundary conditions, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: boundary conditions pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: boundary conditions pada sistem nyata untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada mesh generation". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada mesh generation</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui mekanisme mesh generation langkah demi langkah; Bukti, data, dan contoh pendukung mesh generation; Penerapan mesh generation pada kasus nyata; Batas keabsahan dan kegagalan model mesh generation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada mesh generation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme mesh generation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian besaran dan hubungan kunci pada mesh generation. Pada akhir subbab, pembaca sanggup membedakan mesh generation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada mesh generation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme mesh generation langkah demi langkah dalam besaran dan hubungan kunci pada mesh generation</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesh generation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (mesh generation) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada mesh generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesh generation bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesh generation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada mesh generation diambil kasus yang memuat mesh generation, lalu mesh generation dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesh generation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesh generation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada mesh generation dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, mesh generation meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada mesh generation. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada mesh generation dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mesh generation, kekeliruan khas pembaca adalah tertukar antara mesh generation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian besaran dan hubungan kunci pada mesh generation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mesh generation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada mesh generation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung mesh generation pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mesh generation, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — mesh generation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada mesh generation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mesh generation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mesh generation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada mesh generation yang memuat mesh generation: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada mesh generation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mesh generation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mesh generation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada mesh generation. Ruang subbab sebelumnya ("Mekanisme mesh generation langkah demi langkah") dan subbab berikutnya ("Penerapan mesh generation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme mesh generation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan mesh generation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan mesh generation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian besaran dan hubungan kunci pada mesh generation. Pada akhir subbab, pembaca sanggup membedakan mesh generation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada mesh generation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan mesh generation pada kasus nyata dalam besaran dan hubungan kunci pada mesh generation</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesh generation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (mesh generation) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada mesh generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesh generation bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesh generation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada mesh generation diambil kasus yang memuat mesh generation, lalu mesh generation dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesh generation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesh generation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada mesh generation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung mesh generation") dan subbab berikutnya ("Batas keabsahan dan kegagalan model mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada mesh generation dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mesh generation, kekeliruan khas pembaca adalah tertukar antara mesh generation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian besaran dan hubungan kunci pada mesh generation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mesh generation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada mesh generation</li>
    <li>Pokok kegagalan model mesh generation pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesh generation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (mesh generation) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada mesh generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesh generation bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesh generation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada mesh generation diambil kasus yang memuat mesh generation, lalu mesh generation dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesh generation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesh generation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada mesh generation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan mesh generation pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan mesh generation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada mesh generation dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian besaran dan hubungan kunci pada mesh generation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mesh generation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait mesh generation dalam besaran dan hubungan kunci pada mesh generation</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesh generation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — mesh generation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada mesh generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesh generation bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesh generation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada mesh generation diambil kasus yang memuat mesh generation, lalu mesh generation dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesh generation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesh generation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada mesh generation. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model mesh generation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada mesh generation dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian besaran dan hubungan kunci pada mesh generation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mesh generation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam mesh generation dalam besaran dan hubungan kunci pada mesh generation</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mesh generation, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (mesh generation) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada mesh generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mesh generation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mesh generation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada mesh generation yang memuat mesh generation: diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada mesh generation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mesh generation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mesh generation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada mesh generation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada mesh generation untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang boundary conditions". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Sejarah perkembangan pemahaman tentang boundary conditions</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui bukti, data, dan contoh pendukung boundary conditions; Salah tafsir yang lazim mengenai boundary conditions; Pertanyaan terbuka terkait boundary conditions; Sejarah singkat pemahaman tentang boundary conditions. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang boundary conditions sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang boundary conditions. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai boundary conditions — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang boundary conditions</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung boundary conditions pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti boundary conditions sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — boundary conditions — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang boundary conditions, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur boundary conditions diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi boundary conditions pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus boundary conditions dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada boundary conditions, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data boundary conditions yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang boundary conditions dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang boundary conditions. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, boundary conditions meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang boundary conditions. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil boundary conditions sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang boundary conditions. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok boundary conditions tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai boundary conditions dalam sejarah perkembangan pemahaman tentang boundary conditions</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boundary conditions dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — boundary conditions — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang boundary conditions, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boundary conditions bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boundary conditions dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang boundary conditions diambil kasus yang memuat boundary conditions, lalu boundary conditions dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boundary conditions dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boundary conditions harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang boundary conditions. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung boundary conditions") dan subbab berikutnya ("Pertanyaan terbuka terkait boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang boundary conditions dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada boundary conditions, kekeliruan khas pembaca adalah tertukar antara boundary conditions dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang boundary conditions. Pada akhir subbab, pembaca sanggup membedakan boundary conditions dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang boundary conditions.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait boundary conditions dalam sejarah perkembangan pemahaman tentang boundary conditions</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boundary conditions dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Unsur istilah yang menyusunnya (boundary conditions) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang boundary conditions umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boundary conditions bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boundary conditions dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang boundary conditions diambil kasus yang memuat boundary conditions, lalu boundary conditions dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boundary conditions dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boundary conditions harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang boundary conditions dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai boundary conditions") dan subbab berikutnya ("Sejarah singkat pemahaman tentang boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang boundary conditions dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang boundary conditions. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boundary conditions dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang boundary conditions dalam sejarah perkembangan pemahaman tentang boundary conditions</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti boundary conditions sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — boundary conditions — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang boundary conditions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur boundary conditions diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi boundary conditions pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus boundary conditions dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada boundary conditions, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data boundary conditions yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang boundary conditions dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang boundary conditions dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait boundary conditions") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil boundary conditions sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang boundary conditions. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai boundary conditions — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan boundary conditions dalam sejarah perkembangan pemahaman tentang boundary conditions</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boundary conditions dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (boundary conditions) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang boundary conditions umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boundary conditions bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boundary conditions dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang boundary conditions diambil kasus yang memuat boundary conditions, lalu boundary conditions dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boundary conditions dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boundary conditions harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang boundary conditions. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang boundary conditions") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang boundary conditions dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada boundary conditions, kekeliruan khas pembaca adalah tertukar antara boundary conditions dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang boundary conditions. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok boundary conditions tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam boundary conditions dalam sejarah perkembangan pemahaman tentang boundary conditions</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti boundary conditions sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — boundary conditions — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang boundary conditions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur boundary conditions diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi boundary conditions pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus boundary conditions dari awal sampai akhir: rumusan soal, penerapan pakem model perangkat SPICE tersedia langsung dari pustaka pada boundary conditions, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data boundary conditions yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang boundary conditions dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang boundary conditions. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang boundary conditions untuk dipakai pada bab berikutnya, "Mesh generation". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil boundary conditions sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Mesh generation</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian mesh generation dan kedudukannya dalam bab ini; Penerapan mesh generation pada kasus nyata; Batas keabsahan dan kegagalan model mesh generation; Teknik pengukuran yang terkait dengan mesh generation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mesh generation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian mesh generation dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian mesh generation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mesh generation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian mesh generation dalam mesh generation</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesh generation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (mesh generation) diurai lebih dulu, sebab kekeliruan pada mesh generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesh generation bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesh generation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mesh generation diambil kasus yang memuat mesh generation, lalu mesh generation dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesh generation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesh generation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mesh generation. Ruang subbab berikutnya ("Penerapan mesh generation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, mesh generation meletakkan bekal bagi seluruh rangkaian mesh generation. Ke depan, hasilnya diteruskan ke "Penerapan mesh generation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan mesh generation dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan mesh generation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian mesh generation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mesh generation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan mesh generation pada kasus nyata dalam mesh generation</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mesh generation, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — mesh generation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mesh generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mesh generation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mesh generation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mesh generation yang memuat mesh generation: diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada mesh generation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mesh generation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mesh generation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mesh generation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian mesh generation dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian mesh generation dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mesh generation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (metode elemen hingga bekerja di kawasan frekuensi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian mesh generation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mesh generation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mesh generation</li>
    <li>Pokok kegagalan model mesh generation pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesh generation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — mesh generation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mesh generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesh generation bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesh generation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mesh generation diambil kasus yang memuat mesh generation, lalu mesh generation dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesh generation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesh generation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mesh generation. Ruang subbab sebelumnya ("Penerapan mesh generation pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan mesh generation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan mesh generation dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian mesh generation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mesh generation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan mesh generation dalam mesh generation</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mesh generation, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — mesh generation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mesh generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mesh generation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mesh generation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mesh generation yang memuat mesh generation: diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada mesh generation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mesh generation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mesh generation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mesh generation. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model mesh generation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mesh generation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SPICE menganalisis DC, AC, dan transien rangkaian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian mesh generation. Pada akhir subbab, pembaca sanggup membedakan mesh generation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mesh generation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam mesh generation dalam mesh generation</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mesh generation, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — mesh generation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mesh generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mesh generation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mesh generation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mesh generation yang memuat mesh generation: diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada mesh generation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mesh generation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mesh generation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mesh generation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan mesh generation") dan subbab berikutnya ("Sintesis sementara mengenai mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian mesh generation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mesh generation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai mesh generation dalam mesh generation</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesh generation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — mesh generation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mesh generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesh generation bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesh generation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mesh generation diambil kasus yang memuat mesh generation, lalu mesh generation dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesh generation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesh generation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mesh generation. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mesh generation untuk dipakai pada bab berikutnya, "Studi kasus: method of Moments (MoM) pada sistem nyata". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan mesh generation dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Studi kasus: method of Moments (MoM) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian method of Moments (MoM) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar method of Moments (MoM); Bukti, data, dan contoh pendukung method of Moments (MoM); Penerapan method of Moments (MoM) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: method of Moments (MoM) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian method of Moments (MoM) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian studi kasus: method of Moments (MoM) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan method of Moments (MoM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: method of Moments (MoM) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian method of Moments (MoM) dalam studi kasus: method of Moments (MoM) pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah method of Moments (MoM), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — method of Moments (MoM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: method of Moments (MoM) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks method of Moments (MoM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada method of Moments (MoM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: method of Moments (MoM) pada sistem nyata yang memuat method of Moments (MoM): diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada method of Moments (MoM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada method of Moments (MoM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada method of Moments (MoM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: method of Moments (MoM) pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, method of Moments (MoM) meletakkan bekal bagi seluruh rangkaian studi kasus: method of Moments (MoM) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian studi kasus: method of Moments (MoM) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai method of Moments (MoM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: method of Moments (MoM) pada sistem nyata</li>
    <li>Pokok hubungan dasar method of Moments (MoM) pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti method of Moments (MoM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Pembaca dikenalkan pada kosakata pokoknya — method of Moments (MoM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: method of Moments (MoM) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur method of Moments (MoM) diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi method of Moments (MoM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus method of Moments (MoM) dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada method of Moments (MoM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data method of Moments (MoM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang method of Moments (MoM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: method of Moments (MoM) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian method of Moments (MoM) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian method of Moments (MoM) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil method of Moments (MoM) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada method of Moments (MoM) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: method of Moments (MoM) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian studi kasus: method of Moments (MoM) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil method of Moments (MoM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: method of Moments (MoM) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung method of Moments (MoM) pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah method of Moments (MoM), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Pembaca dikenalkan pada kosakata pokoknya — method of Moments (MoM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: method of Moments (MoM) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks method of Moments (MoM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada method of Moments (MoM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: method of Moments (MoM) pada sistem nyata yang memuat method of Moments (MoM): diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada method of Moments (MoM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada method of Moments (MoM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada method of Moments (MoM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: method of Moments (MoM) pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar method of Moments (MoM)") dan subbab berikutnya ("Penerapan method of Moments (MoM) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar method of Moments (MoM)" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan method of Moments (MoM) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan method of Moments (MoM) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian studi kasus: method of Moments (MoM) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai method of Moments (MoM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan method of Moments (MoM) pada kasus nyata dalam studi kasus: method of Moments (MoM) pada sistem nyata</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti method of Moments (MoM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — method of Moments (MoM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: method of Moments (MoM) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur method of Moments (MoM) diringkas oleh pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi method of Moments (MoM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus method of Moments (MoM) dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada method of Moments (MoM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data method of Moments (MoM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang method of Moments (MoM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: method of Moments (MoM) pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung method of Moments (MoM)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung method of Moments (MoM)" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil method of Moments (MoM) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada method of Moments (MoM) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: method of Moments (MoM) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kopling FDTD-SPICE menangani elemen nonlinear, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian studi kasus: method of Moments (MoM) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan method of Moments (MoM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: method of Moments (MoM) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: method of Moments (MoM) pada sistem nyata</li>
    <li>Pokok kegagalan model method of Moments (MoM) pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah method of Moments (MoM), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — method of Moments (MoM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: method of Moments (MoM) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks method of Moments (MoM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada method of Moments (MoM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: method of Moments (MoM) pada sistem nyata yang memuat method of Moments (MoM): diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada method of Moments (MoM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada method of Moments (MoM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada method of Moments (MoM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: method of Moments (MoM) pada sistem nyata. Ruang subbab sebelumnya ("Penerapan method of Moments (MoM) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan method of Moments (MoM) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian studi kasus: method of Moments (MoM) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok method of Moments (MoM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang method of Moments (MoM) dalam studi kasus: method of Moments (MoM) pada sistem nyata</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti method of Moments (MoM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — method of Moments (MoM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: method of Moments (MoM) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur method of Moments (MoM) diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi method of Moments (MoM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus method of Moments (MoM) dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada method of Moments (MoM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data method of Moments (MoM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang method of Moments (MoM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: method of Moments (MoM) pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model method of Moments (MoM)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model method of Moments (MoM)" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil method of Moments (MoM) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian studi kasus: method of Moments (MoM) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok method of Moments (MoM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam method of Moments (MoM) dalam studi kasus: method of Moments (MoM) pada sistem nyata</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: method of Moments (MoM) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — method of Moments (MoM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: method of Moments (MoM) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada method of Moments (MoM) bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal method of Moments (MoM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: method of Moments (MoM) pada sistem nyata diambil kasus yang memuat method of Moments (MoM), lalu method of Moments (MoM) dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data method of Moments (MoM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga method of Moments (MoM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: method of Moments (MoM) pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang method of Moments (MoM)" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: method of Moments (MoM) pada sistem nyata untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar boundary conditions". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan studi kasus: method of Moments (MoM) pada sistem nyata dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pertanyaan terbuka seputar boundary conditions</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui bukti, data, dan contoh pendukung boundary conditions; Batas keabsahan dan kegagalan model boundary conditions; Sejarah singkat pemahaman tentang boundary conditions; Teknik pengukuran yang terkait dengan boundary conditions. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar boundary conditions sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian pertanyaan terbuka seputar boundary conditions. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai boundary conditions — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar boundary conditions</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung boundary conditions pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti boundary conditions sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (boundary conditions) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar boundary conditions umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur boundary conditions diringkas oleh pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi boundary conditions pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus boundary conditions dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada boundary conditions, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data boundary conditions yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang boundary conditions dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar boundary conditions dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, boundary conditions meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar boundary conditions. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil boundary conditions sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian pertanyaan terbuka seputar boundary conditions. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai boundary conditions — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar boundary conditions</li>
    <li>Pokok kegagalan model boundary conditions pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boundary conditions, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — boundary conditions — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar boundary conditions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boundary conditions.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boundary conditions, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar boundary conditions yang memuat boundary conditions: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada boundary conditions baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boundary conditions diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boundary conditions, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar boundary conditions dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung boundary conditions") dan subbab berikutnya ("Sejarah singkat pemahaman tentang boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian pertanyaan terbuka seputar boundary conditions. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boundary conditions dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang boundary conditions dalam pertanyaan terbuka seputar boundary conditions</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boundary conditions dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — boundary conditions — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar boundary conditions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boundary conditions bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boundary conditions dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar boundary conditions diambil kasus yang memuat boundary conditions, lalu boundary conditions dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boundary conditions dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boundary conditions harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar boundary conditions dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model boundary conditions") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar boundary conditions dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian pertanyaan terbuka seputar boundary conditions. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boundary conditions dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan boundary conditions dalam pertanyaan terbuka seputar boundary conditions</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti boundary conditions sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Pembaca dikenalkan pada kosakata pokoknya — boundary conditions — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar boundary conditions, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur boundary conditions diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi boundary conditions pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus boundary conditions dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada boundary conditions, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data boundary conditions yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang boundary conditions dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar boundary conditions. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang boundary conditions") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil boundary conditions sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada boundary conditions rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar boundary conditions. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian pertanyaan terbuka seputar boundary conditions. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai boundary conditions — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam boundary conditions dalam pertanyaan terbuka seputar boundary conditions</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boundary conditions, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Unsur istilah yang menyusunnya (boundary conditions) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar boundary conditions umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boundary conditions.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boundary conditions, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar boundary conditions yang memuat boundary conditions: diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada boundary conditions baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boundary conditions diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boundary conditions, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar boundary conditions. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar boundary conditions untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada aplikasi scattering dan antenna". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Besaran dan hubungan kunci pada aplikasi scattering dan antenna</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini; Mekanisme aplikasi scattering dan antenna langkah demi langkah; Penerapan aplikasi scattering dan antenna pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi scattering dan antenna. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi scattering dan antenna sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi scattering dan antenna. Pada akhir subbab, pembaca sanggup membedakan aplikasi scattering dari antenna dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi scattering dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi scattering dan antenna, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — aplikasi scattering; antenna — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi scattering dan antenna.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi scattering dan antenna, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi scattering dan antenna yang memuat aplikasi scattering: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada aplikasi scattering dan antenna baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi scattering diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi scattering dan antenna, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna. Ruang subbab berikutnya ("Mekanisme aplikasi scattering dan antenna langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi scattering dan antenna meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada aplikasi scattering dan antenna. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi scattering dan antenna langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi scattering dan antenna langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi scattering dan antenna. Pada akhir subbab, pembaca sanggup membedakan aplikasi scattering dari antenna dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi scattering dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna</li>
    <li>Pokok antenna langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi scattering dan antenna sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (aplikasi scattering; antenna) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi scattering dan antenna umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi scattering dan antenna diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi scattering dan antenna pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi scattering dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada aplikasi scattering dan antenna, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi scattering yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi scattering dan antenna dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi scattering dan antenna dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi scattering dan antenna pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi scattering dan antenna pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi scattering dan antenna sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi scattering dan antenna rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi scattering dan antenna pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi scattering dan antenna. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi scattering dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi scattering dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna</li>
    <li>Pokok antenna pada kasus nyata pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi scattering dan antenna, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — aplikasi scattering; antenna — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi scattering dan antenna.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi scattering dan antenna, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi scattering dan antenna yang memuat aplikasi scattering: diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada aplikasi scattering dan antenna baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi scattering diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi scattering dan antenna, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi scattering dan antenna dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi scattering dan antenna langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi scattering dan antenna langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi scattering dan antenna ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (FDTD memperbarui medan pada grid Yee langkah demi langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi scattering dan antenna. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi scattering tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna</li>
    <li>Pokok kegagalan model aplikasi scattering pada subbab ini</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi scattering dan antenna, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — aplikasi scattering; antenna — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi scattering dan antenna.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi scattering dan antenna, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi scattering dan antenna yang memuat aplikasi scattering: diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada aplikasi scattering dan antenna baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi scattering diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi scattering dan antenna, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi scattering dan antenna dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi scattering dan antenna pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi scattering dan antenna pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi scattering dan antenna. Pada akhir subbab, pembaca sanggup membedakan aplikasi scattering dari antenna dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi scattering dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi scattering dan antenna dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (aplikasi scattering; antenna) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi scattering dan antenna umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi scattering dan antenna bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi scattering dan antenna dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi scattering dan antenna diambil kasus yang memuat aplikasi scattering, lalu aplikasi scattering dan antenna dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi scattering dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi scattering dan antenna harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi scattering dan antenna") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi scattering dan antenna" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi scattering dan antenna dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi scattering dan antenna. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi scattering — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi scattering dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi scattering dan antenna sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (aplikasi scattering; antenna) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi scattering dan antenna umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi scattering dan antenna diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi scattering dan antenna pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi scattering dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada aplikasi scattering dan antenna, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi scattering yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi scattering dan antenna dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi scattering dan antenna dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi scattering dan antenna" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada aplikasi scattering dan antenna untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi scattering dan antenna". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi scattering dan antenna sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi scattering dan antenna rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada aplikasi scattering dan antenna. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SPICE menganalisis DC, AC, dan transien rangkaian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Bukti dan data mengenai aplikasi scattering dan antenna</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini; Mekanisme aplikasi scattering dan antenna langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi scattering dan antenna; Pertanyaan terbuka terkait aplikasi scattering dan antenna. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi scattering dan antenna sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian bukti dan data mengenai aplikasi scattering dan antenna. Pada akhir subbab, pembaca sanggup membedakan aplikasi scattering dari antenna dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi scattering dan antenna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi scattering dalam bukti dan data mengenai aplikasi scattering dan antenna</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi scattering dan antenna sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — aplikasi scattering; antenna — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi scattering dan antenna. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi scattering dan antenna diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi scattering dan antenna pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi scattering dari awal sampai akhir: rumusan soal, penerapan pakem model perangkat SPICE tersedia langsung dari pustaka pada aplikasi scattering dan antenna, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi scattering yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi scattering dan antenna dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi scattering dan antenna. Ruang subbab berikutnya ("Mekanisme aplikasi scattering dan antenna langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi scattering dan antenna meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi scattering dan antenna. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi scattering dan antenna langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi scattering dan antenna sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi scattering dan antenna langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian bukti dan data mengenai aplikasi scattering dan antenna. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi scattering dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi scattering dalam bukti dan data mengenai aplikasi scattering dan antenna</li>
    <li>Pokok antenna langkah demi langkah pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi scattering dan antenna, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi scattering; antenna — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi scattering dan antenna, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi scattering dan antenna.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi scattering dan antenna, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi scattering dan antenna yang memuat aplikasi scattering: diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada aplikasi scattering dan antenna baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi scattering diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi scattering dan antenna, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi scattering dan antenna dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi scattering dan antenna ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kopling FDTD-SPICE menangani elemen nonlinear); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian bukti dan data mengenai aplikasi scattering dan antenna. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi scattering tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai aplikasi scattering dan antenna</li>
    <li>Pokok kegagalan model aplikasi scattering pada subbab ini</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi scattering dan antenna dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (aplikasi scattering; antenna) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi scattering dan antenna umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi scattering dan antenna bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi scattering dan antenna dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi scattering dan antenna diambil kasus yang memuat aplikasi scattering, lalu aplikasi scattering dan antenna dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi scattering dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi scattering dan antenna harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi scattering dan antenna. Ruang subbab sebelumnya ("Mekanisme aplikasi scattering dan antenna langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi scattering dan antenna langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi scattering dan antenna dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian bukti dan data mengenai aplikasi scattering dan antenna. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi scattering tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi scattering dalam bukti dan data mengenai aplikasi scattering dan antenna</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi scattering dan antenna, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — aplikasi scattering; antenna — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi scattering dan antenna. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi scattering dan antenna.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi scattering dan antenna, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi scattering dan antenna yang memuat aplikasi scattering: diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada aplikasi scattering dan antenna baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi scattering diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi scattering dan antenna, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi scattering dan antenna. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi scattering dan antenna") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi scattering dan antenna" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian bukti dan data mengenai aplikasi scattering dan antenna. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi scattering dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi scattering dalam bukti dan data mengenai aplikasi scattering dan antenna</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi scattering dan antenna dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Unsur istilah yang menyusunnya (aplikasi scattering; antenna) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi scattering dan antenna umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi scattering dan antenna bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi scattering dan antenna dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi scattering dan antenna diambil kasus yang memuat aplikasi scattering, lalu aplikasi scattering dan antenna dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi scattering dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi scattering dan antenna harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi scattering dan antenna. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi scattering dan antenna") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi scattering dan antenna" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi scattering dan antenna dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi scattering dan antenna, kekeliruan khas pembaca adalah tertukar antara aplikasi scattering dan antenna, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian bukti dan data mengenai aplikasi scattering dan antenna. Pada akhir subbab, pembaca sanggup membedakan aplikasi scattering dari antenna dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi scattering dan antenna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi scattering dalam bukti dan data mengenai aplikasi scattering dan antenna</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi scattering dan antenna dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — aplikasi scattering; antenna — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi scattering dan antenna. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi scattering dan antenna bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi scattering dan antenna dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi scattering dan antenna diambil kasus yang memuat aplikasi scattering, lalu aplikasi scattering dan antenna dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi scattering dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi scattering dan antenna harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi scattering dan antenna. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi scattering dan antenna" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi scattering dan antenna untuk dipakai pada bab berikutnya, "Mekanisme di balik finite Element Method (FEM)". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi scattering dan antenna dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Mekanisme di balik finite Element Method (FEM)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian finite Element Method (FEM) dan kedudukannya dalam bab ini; Mekanisme finite Element Method (FEM) langkah demi langkah; Pertanyaan terbuka terkait finite Element Method (FEM); Teknik pengukuran yang terkait dengan finite Element Method (FEM). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik finite Element Method (FEM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian finite Element Method (FEM) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian mekanisme di balik finite Element Method (FEM). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite Element Method (FEM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian finite Element Method (FEM) dalam mekanisme di balik finite Element Method (FEM)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite Element Method (FEM) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Pembaca dikenalkan pada kosakata pokoknya — finite Element Method (FEM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik finite Element Method (FEM), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite Element Method (FEM) bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite Element Method (FEM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik finite Element Method (FEM) diambil kasus yang memuat finite Element Method (FEM), lalu finite Element Method (FEM) dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite Element Method (FEM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite Element Method (FEM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik finite Element Method (FEM) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme finite Element Method (FEM) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, finite Element Method (FEM) meletakkan bekal bagi seluruh rangkaian mekanisme di balik finite Element Method (FEM). Ke depan, hasilnya diteruskan ke "Mekanisme finite Element Method (FEM) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan mekanisme di balik finite Element Method (FEM) dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme finite Element Method (FEM) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian mekanisme di balik finite Element Method (FEM). Pada akhir subbab, pembaca sanggup membedakan finite Element Method (FEM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik finite Element Method (FEM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme finite Element Method (FEM) langkah demi langkah dalam mekanisme di balik finite Element Method (FEM)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite Element Method (FEM) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (finite Element Method (FEM)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik finite Element Method (FEM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite Element Method (FEM) bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite Element Method (FEM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik finite Element Method (FEM) diambil kasus yang memuat finite Element Method (FEM), lalu finite Element Method (FEM) dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite Element Method (FEM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite Element Method (FEM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik finite Element Method (FEM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian finite Element Method (FEM) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian finite Element Method (FEM) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait finite Element Method (FEM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan mekanisme di balik finite Element Method (FEM) dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada finite Element Method (FEM), kekeliruan khas pembaca adalah tertukar antara finite Element Method (FEM) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait finite Element Method (FEM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian mekanisme di balik finite Element Method (FEM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite Element Method (FEM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait finite Element Method (FEM) dalam mekanisme di balik finite Element Method (FEM)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite Element Method (FEM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — finite Element Method (FEM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik finite Element Method (FEM), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite Element Method (FEM) diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite Element Method (FEM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite Element Method (FEM) dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada finite Element Method (FEM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite Element Method (FEM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite Element Method (FEM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik finite Element Method (FEM). Ruang subbab sebelumnya ("Mekanisme finite Element Method (FEM) langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme finite Element Method (FEM) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan finite Element Method (FEM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite Element Method (FEM) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan finite Element Method (FEM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian mekanisme di balik finite Element Method (FEM). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite Element Method (FEM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan finite Element Method (FEM) dalam mekanisme di balik finite Element Method (FEM)</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite Element Method (FEM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — finite Element Method (FEM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik finite Element Method (FEM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite Element Method (FEM) diringkas oleh pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite Element Method (FEM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite Element Method (FEM) dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada finite Element Method (FEM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite Element Method (FEM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite Element Method (FEM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik finite Element Method (FEM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait finite Element Method (FEM)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait finite Element Method (FEM)" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam finite Element Method (FEM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite Element Method (FEM) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada finite Element Method (FEM) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik finite Element Method (FEM). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kopling FDTD-SPICE menangani elemen nonlinear, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam finite Element Method (FEM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian mekanisme di balik finite Element Method (FEM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite Element Method (FEM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam finite Element Method (FEM) dalam mekanisme di balik finite Element Method (FEM)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite Element Method (FEM) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (finite Element Method (FEM)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik finite Element Method (FEM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite Element Method (FEM) bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite Element Method (FEM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik finite Element Method (FEM) diambil kasus yang memuat finite Element Method (FEM), lalu finite Element Method (FEM) dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite Element Method (FEM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite Element Method (FEM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik finite Element Method (FEM). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan finite Element Method (FEM)") dan subbab berikutnya ("Sintesis sementara mengenai finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan finite Element Method (FEM)" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai finite Element Method (FEM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan mekanisme di balik finite Element Method (FEM) dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai finite Element Method (FEM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian mekanisme di balik finite Element Method (FEM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil finite Element Method (FEM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai finite Element Method (FEM) dalam mekanisme di balik finite Element Method (FEM)</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite Element Method (FEM), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Pembaca dikenalkan pada kosakata pokoknya — finite Element Method (FEM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik finite Element Method (FEM), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite Element Method (FEM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite Element Method (FEM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik finite Element Method (FEM) yang memuat finite Element Method (FEM): diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada finite Element Method (FEM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite Element Method (FEM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite Element Method (FEM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik finite Element Method (FEM). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam finite Element Method (FEM)" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik finite Element Method (FEM) untuk dipakai pada bab berikutnya, "Model teoretis untuk boundary conditions". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Model teoretis untuk boundary conditions</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui bukti, data, dan contoh pendukung boundary conditions; Batas keabsahan dan kegagalan model boundary conditions; Salah tafsir yang lazim mengenai boundary conditions; Perbandingan dengan pendekatan lain dalam boundary conditions. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk boundary conditions sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian model teoretis untuk boundary conditions. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai boundary conditions — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk boundary conditions</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung boundary conditions pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boundary conditions, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — boundary conditions — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk boundary conditions, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boundary conditions.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boundary conditions, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk boundary conditions yang memuat boundary conditions: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada boundary conditions baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boundary conditions diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boundary conditions, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk boundary conditions dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, boundary conditions meletakkan bekal bagi seluruh rangkaian model teoretis untuk boundary conditions. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian model teoretis untuk boundary conditions. Pada akhir subbab, pembaca sanggup membedakan boundary conditions dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk boundary conditions.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk boundary conditions</li>
    <li>Pokok kegagalan model boundary conditions pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boundary conditions dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — boundary conditions — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk boundary conditions, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boundary conditions bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boundary conditions dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk boundary conditions diambil kasus yang memuat boundary conditions, lalu boundary conditions dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boundary conditions dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boundary conditions harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk boundary conditions dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung boundary conditions") dan subbab berikutnya ("Salah tafsir yang lazim mengenai boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan model teoretis untuk boundary conditions dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian model teoretis untuk boundary conditions. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boundary conditions dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai boundary conditions dalam model teoretis untuk boundary conditions</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boundary conditions, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — boundary conditions — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk boundary conditions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boundary conditions.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boundary conditions, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk boundary conditions yang memuat boundary conditions: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada boundary conditions baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boundary conditions diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boundary conditions, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk boundary conditions dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model boundary conditions") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada boundary conditions ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kopling FDTD-SPICE menangani elemen nonlinear); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian model teoretis untuk boundary conditions. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok boundary conditions tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam boundary conditions dalam model teoretis untuk boundary conditions</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boundary conditions dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — boundary conditions — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk boundary conditions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boundary conditions bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boundary conditions dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk boundary conditions diambil kasus yang memuat boundary conditions, lalu boundary conditions dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boundary conditions dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boundary conditions harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk boundary conditions. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai boundary conditions") dan subbab berikutnya ("Sintesis sementara mengenai boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan model teoretis untuk boundary conditions dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian model teoretis untuk boundary conditions. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boundary conditions dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai boundary conditions dalam model teoretis untuk boundary conditions</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boundary conditions, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (boundary conditions) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk boundary conditions umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boundary conditions.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boundary conditions, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk boundary conditions yang memuat boundary conditions: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada boundary conditions baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boundary conditions diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boundary conditions, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk boundary conditions dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk boundary conditions untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada finite Element Method (FEM)". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Besaran dan hubungan kunci pada finite Element Method (FEM)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian finite Element Method (FEM) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar finite Element Method (FEM); Bukti, data, dan contoh pendukung finite Element Method (FEM); Penerapan finite Element Method (FEM) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada finite Element Method (FEM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian finite Element Method (FEM) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian besaran dan hubungan kunci pada finite Element Method (FEM). Pada akhir subbab, pembaca sanggup membedakan finite Element Method (FEM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada finite Element Method (FEM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian finite Element Method (FEM) dalam besaran dan hubungan kunci pada finite Element Method (FEM)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite Element Method (FEM) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — finite Element Method (FEM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada finite Element Method (FEM), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite Element Method (FEM) bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite Element Method (FEM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada finite Element Method (FEM) diambil kasus yang memuat finite Element Method (FEM), lalu finite Element Method (FEM) dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite Element Method (FEM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite Element Method (FEM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada finite Element Method (FEM). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, finite Element Method (FEM) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada finite Element Method (FEM). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar finite Element Method (FEM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada finite Element Method (FEM) dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar finite Element Method (FEM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian besaran dan hubungan kunci pada finite Element Method (FEM). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite Element Method (FEM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada finite Element Method (FEM)</li>
    <li>Pokok hubungan dasar finite Element Method (FEM) pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite Element Method (FEM), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (finite Element Method (FEM)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada finite Element Method (FEM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite Element Method (FEM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite Element Method (FEM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada finite Element Method (FEM) yang memuat finite Element Method (FEM): diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada finite Element Method (FEM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite Element Method (FEM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite Element Method (FEM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada finite Element Method (FEM). Ruang subbab sebelumnya ("Pengertian finite Element Method (FEM) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian finite Element Method (FEM) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung finite Element Method (FEM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada finite Element Method (FEM) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kopling FDTD-SPICE menangani elemen nonlinear); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung finite Element Method (FEM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian besaran dan hubungan kunci pada finite Element Method (FEM). Pada akhir subbab, pembaca sanggup membedakan finite Element Method (FEM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada finite Element Method (FEM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada finite Element Method (FEM)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung finite Element Method (FEM) pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite Element Method (FEM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — finite Element Method (FEM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada finite Element Method (FEM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite Element Method (FEM) diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite Element Method (FEM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite Element Method (FEM) dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada finite Element Method (FEM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite Element Method (FEM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite Element Method (FEM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada finite Element Method (FEM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar finite Element Method (FEM)") dan subbab berikutnya ("Penerapan finite Element Method (FEM) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar finite Element Method (FEM)" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan finite Element Method (FEM) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite Element Method (FEM) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan finite Element Method (FEM) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian besaran dan hubungan kunci pada finite Element Method (FEM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite Element Method (FEM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan finite Element Method (FEM) pada kasus nyata dalam besaran dan hubungan kunci pada finite Element Method (FEM)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite Element Method (FEM) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — finite Element Method (FEM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada finite Element Method (FEM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite Element Method (FEM) bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite Element Method (FEM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada finite Element Method (FEM) diambil kasus yang memuat finite Element Method (FEM), lalu finite Element Method (FEM) dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite Element Method (FEM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite Element Method (FEM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada finite Element Method (FEM). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung finite Element Method (FEM)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung finite Element Method (FEM)" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai finite Element Method (FEM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada finite Element Method (FEM) dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada finite Element Method (FEM), kekeliruan khas pembaca adalah tertukar antara finite Element Method (FEM) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai finite Element Method (FEM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian besaran dan hubungan kunci pada finite Element Method (FEM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil finite Element Method (FEM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai finite Element Method (FEM) dalam besaran dan hubungan kunci pada finite Element Method (FEM)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite Element Method (FEM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (finite Element Method (FEM)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada finite Element Method (FEM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite Element Method (FEM) diringkas oleh pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite Element Method (FEM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite Element Method (FEM) dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada finite Element Method (FEM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite Element Method (FEM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite Element Method (FEM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada finite Element Method (FEM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan finite Element Method (FEM) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan finite Element Method (FEM) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait finite Element Method (FEM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite Element Method (FEM) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada finite Element Method (FEM) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada finite Element Method (FEM). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kopling FDTD-SPICE menangani elemen nonlinear, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait finite Element Method (FEM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian besaran dan hubungan kunci pada finite Element Method (FEM). Pada akhir subbab, pembaca sanggup membedakan finite Element Method (FEM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada finite Element Method (FEM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait finite Element Method (FEM) dalam besaran dan hubungan kunci pada finite Element Method (FEM)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite Element Method (FEM), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — finite Element Method (FEM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada finite Element Method (FEM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite Element Method (FEM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite Element Method (FEM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada finite Element Method (FEM) yang memuat finite Element Method (FEM): diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada finite Element Method (FEM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite Element Method (FEM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite Element Method (FEM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada finite Element Method (FEM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai finite Element Method (FEM)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai finite Element Method (FEM)" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam finite Element Method (FEM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam finite Element Method (FEM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian besaran dan hubungan kunci pada finite Element Method (FEM). Pada akhir subbab, pembaca sanggup membedakan finite Element Method (FEM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada finite Element Method (FEM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam finite Element Method (FEM) dalam besaran dan hubungan kunci pada finite Element Method (FEM)</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite Element Method (FEM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — finite Element Method (FEM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada finite Element Method (FEM), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite Element Method (FEM) diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite Element Method (FEM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite Element Method (FEM) dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada finite Element Method (FEM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite Element Method (FEM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite Element Method (FEM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada finite Element Method (FEM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait finite Element Method (FEM)" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada finite Element Method (FEM) untuk dipakai pada bab berikutnya, "Model teoretis untuk mesh generation". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite Element Method (FEM) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Model teoretis untuk mesh generation</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian mesh generation dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung mesh generation; Penerapan mesh generation pada kasus nyata; Salah tafsir yang lazim mengenai mesh generation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk mesh generation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian mesh generation dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian model teoretis untuk mesh generation. Pada akhir subbab, pembaca sanggup membedakan mesh generation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk mesh generation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian mesh generation dalam model teoretis untuk mesh generation</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mesh generation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (mesh generation) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk mesh generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mesh generation diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mesh generation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mesh generation dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada mesh generation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mesh generation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mesh generation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk mesh generation dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, mesh generation meletakkan bekal bagi seluruh rangkaian model teoretis untuk mesh generation. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mesh generation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian model teoretis untuk mesh generation. Pada akhir subbab, pembaca sanggup membedakan mesh generation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk mesh generation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk mesh generation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung mesh generation pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mesh generation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (mesh generation) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk mesh generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mesh generation diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mesh generation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mesh generation dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada mesh generation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mesh generation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mesh generation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk mesh generation. Ruang subbab sebelumnya ("Pengertian mesh generation dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan mesh generation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian mesh generation dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan mesh generation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mesh generation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan mesh generation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian model teoretis untuk mesh generation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mesh generation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan mesh generation pada kasus nyata dalam model teoretis untuk mesh generation</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mesh generation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (mesh generation) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk mesh generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mesh generation diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mesh generation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mesh generation dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada mesh generation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mesh generation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mesh generation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk mesh generation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung mesh generation") dan subbab berikutnya ("Salah tafsir yang lazim mengenai mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mesh generation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mesh generation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk mesh generation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kepadatan mesh menentukan akurasi dan waktu komputasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian model teoretis untuk mesh generation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mesh generation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai mesh generation dalam model teoretis untuk mesh generation</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesh generation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — mesh generation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk mesh generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesh generation bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesh generation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk mesh generation diambil kasus yang memuat mesh generation, lalu mesh generation dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesh generation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesh generation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk mesh generation. Ruang subbab sebelumnya ("Penerapan mesh generation pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan mesh generation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan model teoretis untuk mesh generation dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mesh generation, kekeliruan khas pembaca adalah tertukar antara mesh generation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian model teoretis untuk mesh generation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mesh generation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait mesh generation dalam model teoretis untuk mesh generation</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesh generation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (mesh generation) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk mesh generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesh generation bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesh generation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk mesh generation diambil kasus yang memuat mesh generation, lalu mesh generation dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesh generation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesh generation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk mesh generation. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai mesh generation") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan model teoretis untuk mesh generation dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian model teoretis untuk mesh generation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mesh generation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan mesh generation dalam model teoretis untuk mesh generation</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mesh generation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — mesh generation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk mesh generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mesh generation diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mesh generation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mesh generation dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada mesh generation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mesh generation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mesh generation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk mesh generation. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait mesh generation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mesh generation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mesh generation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk mesh generation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem model perangkat SPICE tersedia langsung dari pustaka, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian model teoretis untuk mesh generation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mesh generation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam mesh generation dalam model teoretis untuk mesh generation</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mesh generation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (mesh generation) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk mesh generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mesh generation diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mesh generation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mesh generation dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada mesh generation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mesh generation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mesh generation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk mesh generation. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk mesh generation untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada boundary conditions". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mesh generation sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Parameter penentu dan sensitivitasnya pada boundary conditions</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian boundary conditions dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar boundary conditions; Mekanisme boundary conditions langkah demi langkah; Penerapan boundary conditions pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada boundary conditions sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian boundary conditions dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada boundary conditions. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boundary conditions dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian boundary conditions dalam parameter penentu dan sensitivitasnya pada boundary conditions</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti boundary conditions sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — boundary conditions — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada boundary conditions, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur boundary conditions diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi boundary conditions pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus boundary conditions dari awal sampai akhir: rumusan soal, penerapan pakem model perangkat SPICE tersedia langsung dari pustaka pada boundary conditions, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data boundary conditions yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang boundary conditions dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada boundary conditions dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, boundary conditions meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada boundary conditions. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil boundary conditions sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada boundary conditions. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boundary conditions dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada boundary conditions</li>
    <li>Pokok hubungan dasar boundary conditions pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boundary conditions dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — boundary conditions — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada boundary conditions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boundary conditions bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boundary conditions dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada boundary conditions diambil kasus yang memuat boundary conditions, lalu boundary conditions dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boundary conditions dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boundary conditions harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada boundary conditions. Ruang subbab sebelumnya ("Pengertian boundary conditions dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme boundary conditions langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian boundary conditions dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme boundary conditions langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada boundary conditions dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada boundary conditions, kekeliruan khas pembaca adalah tertukar antara boundary conditions dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme boundary conditions langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada boundary conditions. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai boundary conditions — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme boundary conditions langkah demi langkah dalam parameter penentu dan sensitivitasnya pada boundary conditions</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah boundary conditions, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Unsur istilah yang menyusunnya (boundary conditions) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada boundary conditions umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks boundary conditions.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada boundary conditions, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada boundary conditions yang memuat boundary conditions: diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada boundary conditions baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada boundary conditions diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada boundary conditions, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada boundary conditions dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar boundary conditions") dan subbab berikutnya ("Penerapan boundary conditions pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan boundary conditions pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada boundary conditions ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (FDTD memperbarui medan pada grid Yee langkah demi langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan boundary conditions pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada boundary conditions. Pada akhir subbab, pembaca sanggup membedakan boundary conditions dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada boundary conditions.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan boundary conditions pada kasus nyata dalam parameter penentu dan sensitivitasnya pada boundary conditions</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti boundary conditions sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — boundary conditions — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada boundary conditions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur boundary conditions diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi boundary conditions pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus boundary conditions dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada boundary conditions, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data boundary conditions yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang boundary conditions dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada boundary conditions. Ruang subbab sebelumnya ("Mekanisme boundary conditions langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme boundary conditions langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil boundary conditions sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada boundary conditions rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada boundary conditions. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kepadatan mesh menentukan akurasi dan waktu komputasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada boundary conditions. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai boundary conditions — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada boundary conditions</li>
    <li>Pokok kegagalan model boundary conditions pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boundary conditions dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (boundary conditions) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada boundary conditions umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boundary conditions bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boundary conditions dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada boundary conditions diambil kasus yang memuat boundary conditions, lalu boundary conditions dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boundary conditions dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boundary conditions harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada boundary conditions. Ruang subbab sebelumnya ("Penerapan boundary conditions pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan boundary conditions pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada boundary conditions dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada boundary conditions. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok boundary conditions tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait boundary conditions dalam parameter penentu dan sensitivitasnya pada boundary conditions</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boundary conditions dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — boundary conditions — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada boundary conditions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boundary conditions bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boundary conditions dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada boundary conditions diambil kasus yang memuat boundary conditions, lalu boundary conditions dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boundary conditions dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boundary conditions harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada boundary conditions. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model boundary conditions") dan subbab berikutnya ("Sintesis sementara mengenai boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai boundary conditions", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada boundary conditions dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai boundary conditions</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan boundary conditions secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada boundary conditions. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil boundary conditions dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai boundary conditions dalam parameter penentu dan sensitivitasnya pada boundary conditions</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: boundary conditions dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — boundary conditions — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada boundary conditions, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada boundary conditions bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal boundary conditions dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada boundary conditions diambil kasus yang memuat boundary conditions, lalu boundary conditions dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data boundary conditions dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga boundary conditions harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada boundary conditions. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait boundary conditions") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait boundary conditions" sebagai bekal masuk; tanpa bekal itu, boundary conditions kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada boundary conditions untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang finite Element Method (FEM)". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada boundary conditions dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Batas keabsahan uraian tentang finite Element Method (FEM)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui besaran penentu dan hubungan dasar finite Element Method (FEM); Mekanisme finite Element Method (FEM) langkah demi langkah; Bukti, data, dan contoh pendukung finite Element Method (FEM); Sejarah singkat pemahaman tentang finite Element Method (FEM). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang finite Element Method (FEM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar finite Element Method (FEM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian batas keabsahan uraian tentang finite Element Method (FEM). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite Element Method (FEM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang finite Element Method (FEM)</li>
    <li>Pokok hubungan dasar finite Element Method (FEM) pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite Element Method (FEM), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (finite Element Method (FEM)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang finite Element Method (FEM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite Element Method (FEM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite Element Method (FEM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang finite Element Method (FEM) yang memuat finite Element Method (FEM): diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada finite Element Method (FEM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite Element Method (FEM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite Element Method (FEM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang finite Element Method (FEM). Ruang subbab berikutnya ("Mekanisme finite Element Method (FEM) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, finite Element Method (FEM) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang finite Element Method (FEM). Ke depan, hasilnya diteruskan ke "Mekanisme finite Element Method (FEM) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada finite Element Method (FEM) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (model perangkat SPICE tersedia langsung dari pustaka); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme finite Element Method (FEM) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian batas keabsahan uraian tentang finite Element Method (FEM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil finite Element Method (FEM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme finite Element Method (FEM) langkah demi langkah dalam batas keabsahan uraian tentang finite Element Method (FEM)</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite Element Method (FEM), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — finite Element Method (FEM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang finite Element Method (FEM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite Element Method (FEM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite Element Method (FEM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang finite Element Method (FEM) yang memuat finite Element Method (FEM): diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada finite Element Method (FEM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite Element Method (FEM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite Element Method (FEM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang finite Element Method (FEM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar finite Element Method (FEM)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar finite Element Method (FEM)" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung finite Element Method (FEM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada finite Element Method (FEM) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SPICE menganalisis DC, AC, dan transien rangkaian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung finite Element Method (FEM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian batas keabsahan uraian tentang finite Element Method (FEM). Pada akhir subbab, pembaca sanggup membedakan finite Element Method (FEM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang finite Element Method (FEM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang finite Element Method (FEM)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung finite Element Method (FEM) pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite Element Method (FEM) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — finite Element Method (FEM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang finite Element Method (FEM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite Element Method (FEM) bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite Element Method (FEM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang finite Element Method (FEM) diambil kasus yang memuat finite Element Method (FEM), lalu finite Element Method (FEM) dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite Element Method (FEM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite Element Method (FEM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang finite Element Method (FEM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme finite Element Method (FEM) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme finite Element Method (FEM) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang finite Element Method (FEM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang finite Element Method (FEM) dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang finite Element Method (FEM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian batas keabsahan uraian tentang finite Element Method (FEM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil finite Element Method (FEM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang finite Element Method (FEM) dalam batas keabsahan uraian tentang finite Element Method (FEM)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite Element Method (FEM) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — finite Element Method (FEM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang finite Element Method (FEM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite Element Method (FEM) bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite Element Method (FEM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang finite Element Method (FEM) diambil kasus yang memuat finite Element Method (FEM), lalu finite Element Method (FEM) dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite Element Method (FEM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite Element Method (FEM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang finite Element Method (FEM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung finite Element Method (FEM)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung finite Element Method (FEM)" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam finite Element Method (FEM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang finite Element Method (FEM) dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam finite Element Method (FEM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian batas keabsahan uraian tentang finite Element Method (FEM). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite Element Method (FEM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam finite Element Method (FEM) dalam batas keabsahan uraian tentang finite Element Method (FEM)</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite Element Method (FEM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (finite Element Method (FEM)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang finite Element Method (FEM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite Element Method (FEM) diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite Element Method (FEM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite Element Method (FEM) dari awal sampai akhir: rumusan soal, penerapan pakem model perangkat SPICE tersedia langsung dari pustaka pada finite Element Method (FEM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite Element Method (FEM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite Element Method (FEM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang finite Element Method (FEM). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang finite Element Method (FEM)") dan subbab berikutnya ("Sintesis sementara mengenai finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang finite Element Method (FEM)" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai finite Element Method (FEM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite Element Method (FEM) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai finite Element Method (FEM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite Element Method (FEM) secara tepat dalam rangkaian batas keabsahan uraian tentang finite Element Method (FEM). Pada akhir subbab, pembaca sanggup membedakan finite Element Method (FEM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang finite Element Method (FEM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai finite Element Method (FEM) dalam batas keabsahan uraian tentang finite Element Method (FEM)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite Element Method (FEM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — finite Element Method (FEM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang finite Element Method (FEM), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite Element Method (FEM) diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite Element Method (FEM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite Element Method (FEM) dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada finite Element Method (FEM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite Element Method (FEM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite Element Method (FEM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang finite Element Method (FEM). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam finite Element Method (FEM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam finite Element Method (FEM)" sebagai bekal masuk; tanpa bekal itu, finite Element Method (FEM) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang finite Element Method (FEM) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang mesh generation". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite Element Method (FEM) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Salah tafsir yang lazim tentang mesh generation</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian mesh generation dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar mesh generation; Mekanisme mesh generation langkah demi langkah; Bukti, data, dan contoh pendukung mesh generation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang mesh generation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian mesh generation dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian salah tafsir yang lazim tentang mesh generation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mesh generation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian mesh generation dalam salah tafsir yang lazim tentang mesh generation</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mesh generation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — mesh generation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang mesh generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mesh generation diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mesh generation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mesh generation dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada mesh generation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mesh generation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mesh generation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang mesh generation. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, mesh generation meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang mesh generation. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mesh generation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian salah tafsir yang lazim tentang mesh generation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mesh generation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang mesh generation</li>
    <li>Pokok hubungan dasar mesh generation pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mesh generation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (mesh generation) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang mesh generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mesh generation diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mesh generation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mesh generation dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada mesh generation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mesh generation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mesh generation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang mesh generation. Ruang subbab sebelumnya ("Pengertian mesh generation dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme mesh generation langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian mesh generation dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme mesh generation langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mesh generation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mesh generation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang mesh generation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme mesh generation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian salah tafsir yang lazim tentang mesh generation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mesh generation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme mesh generation langkah demi langkah dalam salah tafsir yang lazim tentang mesh generation</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mesh generation, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — mesh generation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang mesh generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mesh generation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mesh generation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang mesh generation yang memuat mesh generation: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada mesh generation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mesh generation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mesh generation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang mesh generation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar mesh generation") dan subbab berikutnya ("Bukti, data, dan contoh pendukung mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mesh generation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kopling FDTD-SPICE menangani elemen nonlinear); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian salah tafsir yang lazim tentang mesh generation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mesh generation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang mesh generation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung mesh generation pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mesh generation, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — mesh generation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang mesh generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mesh generation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mesh generation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang mesh generation yang memuat mesh generation: diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada mesh generation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mesh generation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mesh generation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang mesh generation. Ruang subbab sebelumnya ("Mekanisme mesh generation langkah demi langkah") dan subbab berikutnya ("Penerapan mesh generation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme mesh generation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan mesh generation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan mesh generation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian salah tafsir yang lazim tentang mesh generation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mesh generation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan mesh generation pada kasus nyata dalam salah tafsir yang lazim tentang mesh generation</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesh generation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — mesh generation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang mesh generation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesh generation bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesh generation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang mesh generation diambil kasus yang memuat mesh generation, lalu mesh generation dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesh generation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesh generation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang mesh generation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung mesh generation") dan subbab berikutnya ("Salah tafsir yang lazim mengenai mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang mesh generation dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mesh generation, kekeliruan khas pembaca adalah tertukar antara mesh generation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian salah tafsir yang lazim tentang mesh generation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mesh generation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai mesh generation dalam salah tafsir yang lazim tentang mesh generation</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesh generation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (mesh generation) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang mesh generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesh generation bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesh generation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang mesh generation diambil kasus yang memuat mesh generation, lalu mesh generation dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesh generation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesh generation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang mesh generation. Ruang subbab sebelumnya ("Penerapan mesh generation pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan mesh generation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang mesh generation dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mesh generation, kekeliruan khas pembaca adalah tertukar antara mesh generation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian salah tafsir yang lazim tentang mesh generation. Pada akhir subbab, pembaca sanggup membedakan mesh generation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang mesh generation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam mesh generation dalam salah tafsir yang lazim tentang mesh generation</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mesh generation, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (mesh generation) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang mesh generation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mesh generation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mesh generation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang mesh generation yang memuat mesh generation: diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada mesh generation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mesh generation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mesh generation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang mesh generation. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang mesh generation untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami mesh generation". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Perbandingan pendekatan dalam memahami mesh generation</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui mekanisme mesh generation langkah demi langkah; Bukti, data, dan contoh pendukung mesh generation; Penerapan mesh generation pada kasus nyata; Salah tafsir yang lazim mengenai mesh generation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami mesh generation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme mesh generation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami mesh generation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mesh generation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme mesh generation langkah demi langkah dalam perbandingan pendekatan dalam memahami mesh generation</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mesh generation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — mesh generation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami mesh generation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mesh generation diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mesh generation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mesh generation dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada mesh generation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mesh generation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mesh generation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami mesh generation. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, mesh generation meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami mesh generation. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mesh generation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mesh generation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami mesh generation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami mesh generation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mesh generation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami mesh generation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung mesh generation pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesh generation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — mesh generation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami mesh generation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesh generation bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesh generation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami mesh generation diambil kasus yang memuat mesh generation, lalu mesh generation dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesh generation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesh generation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami mesh generation. Ruang subbab sebelumnya ("Mekanisme mesh generation langkah demi langkah") dan subbab berikutnya ("Penerapan mesh generation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme mesh generation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan mesh generation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami mesh generation dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan mesh generation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami mesh generation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mesh generation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan mesh generation pada kasus nyata dalam perbandingan pendekatan dalam memahami mesh generation</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesh generation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — mesh generation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami mesh generation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesh generation bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesh generation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami mesh generation diambil kasus yang memuat mesh generation, lalu mesh generation dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesh generation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesh generation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami mesh generation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung mesh generation") dan subbab berikutnya ("Salah tafsir yang lazim mengenai mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami mesh generation dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mesh generation, kekeliruan khas pembaca adalah tertukar antara mesh generation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami mesh generation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mesh generation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai mesh generation dalam perbandingan pendekatan dalam memahami mesh generation</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesh generation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — mesh generation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami mesh generation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesh generation bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesh generation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami mesh generation diambil kasus yang memuat mesh generation, lalu mesh generation dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesh generation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesh generation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami mesh generation. Ruang subbab sebelumnya ("Penerapan mesh generation pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan mesh generation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami mesh generation dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mesh generation, kekeliruan khas pembaca adalah tertukar antara mesh generation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami mesh generation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mesh generation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait mesh generation dalam perbandingan pendekatan dalam memahami mesh generation</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesh generation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — mesh generation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami mesh generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesh generation bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesh generation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami mesh generation diambil kasus yang memuat mesh generation, lalu mesh generation dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesh generation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesh generation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami mesh generation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai mesh generation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami mesh generation dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami mesh generation. Pada akhir subbab, pembaca sanggup membedakan mesh generation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami mesh generation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam mesh generation dalam perbandingan pendekatan dalam memahami mesh generation</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mesh generation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — mesh generation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami mesh generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mesh generation diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mesh generation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mesh generation dari awal sampai akhir: rumusan soal, penerapan pakem model perangkat SPICE tersedia langsung dari pustaka pada mesh generation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mesh generation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mesh generation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami mesh generation. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait mesh generation") dan subbab berikutnya ("Sintesis sementara mengenai mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai mesh generation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mesh generation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai mesh generation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mesh generation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami mesh generation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mesh generation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai mesh generation dalam perbandingan pendekatan dalam memahami mesh generation</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mesh generation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — mesh generation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami mesh generation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mesh generation diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mesh generation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mesh generation dari awal sampai akhir: rumusan soal, penerapan pakem model perangkat SPICE tersedia langsung dari pustaka pada mesh generation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mesh generation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mesh generation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami mesh generation. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam mesh generation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam mesh generation" sebagai bekal masuk; tanpa bekal itu, mesh generation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami mesh generation untuk dipakai pada bab berikutnya, "Pendalaman: aplikasi scattering dan antenna". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mesh generation sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Pendalaman: aplikasi scattering dan antenna</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi scattering dan antenna; Mekanisme aplikasi scattering dan antenna langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi scattering dan antenna. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aplikasi scattering dan antenna sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian pendalaman: aplikasi scattering dan antenna. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi scattering dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi scattering dalam pendalaman: aplikasi scattering dan antenna</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi scattering dan antenna sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi scattering; antenna — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi scattering dan antenna, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi scattering dan antenna diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi scattering dan antenna pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi scattering dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada aplikasi scattering dan antenna, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi scattering yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi scattering dan antenna dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi scattering dan antenna dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi scattering dan antenna meletakkan bekal bagi seluruh rangkaian pendalaman: aplikasi scattering dan antenna. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi scattering dan antenna sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian pendalaman: aplikasi scattering dan antenna. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi scattering tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: aplikasi scattering dan antenna</li>
    <li>Pokok hubungan dasar aplikasi scattering pada subbab ini</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi scattering dan antenna, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (aplikasi scattering; antenna) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi scattering dan antenna umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi scattering dan antenna.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi scattering dan antenna, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi scattering dan antenna yang memuat aplikasi scattering: diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada aplikasi scattering dan antenna baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi scattering diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi scattering dan antenna, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi scattering dan antenna. Ruang subbab sebelumnya ("Pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi scattering dan antenna langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi scattering dan antenna dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi scattering dan antenna langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi scattering dan antenna ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SPICE menganalisis DC, AC, dan transien rangkaian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi scattering dan antenna langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian pendalaman: aplikasi scattering dan antenna. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi scattering — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi scattering dalam pendalaman: aplikasi scattering dan antenna</li>
    <li>Pokok antenna langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi scattering dan antenna dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Unsur istilah yang menyusunnya (aplikasi scattering; antenna) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi scattering dan antenna umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi scattering dan antenna bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi scattering dan antenna dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi scattering dan antenna diambil kasus yang memuat aplikasi scattering, lalu aplikasi scattering dan antenna dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi scattering dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi scattering dan antenna harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi scattering dan antenna. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi scattering dan antenna") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi scattering dan antenna" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi scattering dan antenna dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi scattering dan antenna, kekeliruan khas pembaca adalah tertukar antara aplikasi scattering dan antenna, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian pendalaman: aplikasi scattering dan antenna. Pada akhir subbab, pembaca sanggup membedakan aplikasi scattering dari antenna dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: aplikasi scattering dan antenna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: aplikasi scattering dan antenna</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi scattering pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi scattering dan antenna, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Pembaca dikenalkan pada kosakata pokoknya — aplikasi scattering; antenna — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi scattering dan antenna, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi scattering dan antenna.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi scattering dan antenna, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi scattering dan antenna yang memuat aplikasi scattering: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada aplikasi scattering dan antenna baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi scattering diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi scattering dan antenna, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi scattering dan antenna. Ruang subbab sebelumnya ("Mekanisme aplikasi scattering dan antenna langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi scattering dan antenna pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi scattering dan antenna langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi scattering dan antenna pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan aplikasi scattering dan antenna pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian pendalaman: aplikasi scattering dan antenna. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi scattering dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi scattering dalam pendalaman: aplikasi scattering dan antenna</li>
    <li>Pokok antenna pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi scattering dan antenna, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi scattering; antenna — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi scattering dan antenna, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi scattering dan antenna.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi scattering dan antenna, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi scattering dan antenna yang memuat aplikasi scattering: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada aplikasi scattering dan antenna baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi scattering diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi scattering dan antenna, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi scattering dan antenna dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi scattering dan antenna") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi scattering dan antenna" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi scattering dan antenna ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SPICE menganalisis DC, AC, dan transien rangkaian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Batas keabsahan dan kegagalan model aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian pendalaman: aplikasi scattering dan antenna. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi scattering — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: aplikasi scattering dan antenna</li>
    <li>Pokok kegagalan model aplikasi scattering pada subbab ini</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi scattering dan antenna sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — aplikasi scattering; antenna — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi scattering dan antenna, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi scattering dan antenna diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi scattering dan antenna pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi scattering dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada aplikasi scattering dan antenna, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi scattering yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi scattering dan antenna dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi scattering dan antenna dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi scattering dan antenna pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi scattering dan antenna pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi scattering dan antenna", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi scattering dan antenna sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Pertanyaan terbuka terkait aplikasi scattering dan antenna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi scattering dan antenna secara tepat dalam rangkaian pendalaman: aplikasi scattering dan antenna. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi scattering tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi scattering dalam pendalaman: aplikasi scattering dan antenna</li>
    <li>Pokok antenna pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi scattering dan antenna, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (aplikasi scattering; antenna) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi scattering dan antenna umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi scattering dan antenna.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi scattering dan antenna, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi scattering dan antenna yang memuat aplikasi scattering: diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada aplikasi scattering dan antenna baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi scattering diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi scattering dan antenna, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi scattering dan antenna. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi scattering dan antenna") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi scattering dan antenna" sebagai bekal masuk; tanpa bekal itu, aplikasi scattering dan antenna kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: aplikasi scattering dan antenna untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar method of Moments (MoM)". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Pertanyaan terbuka seputar method of Moments (MoM)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian method of Moments (MoM) dan kedudukannya dalam bab ini; Penerapan method of Moments (MoM) pada kasus nyata; Batas keabsahan dan kegagalan model method of Moments (MoM); Pertanyaan terbuka terkait method of Moments (MoM). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar method of Moments (MoM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian method of Moments (MoM) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian pertanyaan terbuka seputar method of Moments (MoM). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai method of Moments (MoM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian method of Moments (MoM) dalam pertanyaan terbuka seputar method of Moments (MoM)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: method of Moments (MoM) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Unsur istilah yang menyusunnya (method of Moments (MoM)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar method of Moments (MoM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada method of Moments (MoM) bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal method of Moments (MoM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar method of Moments (MoM) diambil kasus yang memuat method of Moments (MoM), lalu method of Moments (MoM) dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data method of Moments (MoM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga method of Moments (MoM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar method of Moments (MoM). Ruang subbab berikutnya ("Penerapan method of Moments (MoM) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, method of Moments (MoM) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar method of Moments (MoM). Ke depan, hasilnya diteruskan ke "Penerapan method of Moments (MoM) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar method of Moments (MoM) dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan method of Moments (MoM) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian pertanyaan terbuka seputar method of Moments (MoM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok method of Moments (MoM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan method of Moments (MoM) pada kasus nyata dalam pertanyaan terbuka seputar method of Moments (MoM)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti method of Moments (MoM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — method of Moments (MoM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar method of Moments (MoM), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur method of Moments (MoM) diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi method of Moments (MoM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus method of Moments (MoM) dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada method of Moments (MoM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data method of Moments (MoM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang method of Moments (MoM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar method of Moments (MoM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian method of Moments (MoM) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian method of Moments (MoM) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil method of Moments (MoM) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada method of Moments (MoM) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar method of Moments (MoM). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kepadatan mesh menentukan akurasi dan waktu komputasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian pertanyaan terbuka seputar method of Moments (MoM). Pada akhir subbab, pembaca sanggup membedakan method of Moments (MoM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar method of Moments (MoM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar method of Moments (MoM)</li>
    <li>Pokok kegagalan model method of Moments (MoM) pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: method of Moments (MoM) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (method of Moments (MoM)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar method of Moments (MoM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada method of Moments (MoM) bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal method of Moments (MoM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar method of Moments (MoM) diambil kasus yang memuat method of Moments (MoM), lalu method of Moments (MoM) dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data method of Moments (MoM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga method of Moments (MoM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar method of Moments (MoM). Ruang subbab sebelumnya ("Penerapan method of Moments (MoM) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan method of Moments (MoM) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar method of Moments (MoM) dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian pertanyaan terbuka seputar method of Moments (MoM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok method of Moments (MoM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait method of Moments (MoM) dalam pertanyaan terbuka seputar method of Moments (MoM)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti method of Moments (MoM) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — method of Moments (MoM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar method of Moments (MoM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur method of Moments (MoM) diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi method of Moments (MoM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus method of Moments (MoM) dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada method of Moments (MoM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data method of Moments (MoM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang method of Moments (MoM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar method of Moments (MoM). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model method of Moments (MoM)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model method of Moments (MoM)" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam method of Moments (MoM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil method of Moments (MoM) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam method of Moments (MoM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu method of Moments (MoM) secara tepat dalam rangkaian pertanyaan terbuka seputar method of Moments (MoM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil method of Moments (MoM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam method of Moments (MoM) dalam pertanyaan terbuka seputar method of Moments (MoM)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah method of Moments (MoM), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — method of Moments (MoM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar method of Moments (MoM), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks method of Moments (MoM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada method of Moments (MoM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar method of Moments (MoM) yang memuat method of Moments (MoM): diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada method of Moments (MoM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada method of Moments (MoM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada method of Moments (MoM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar method of Moments (MoM). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait method of Moments (MoM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait method of Moments (MoM)" sebagai bekal masuk; tanpa bekal itu, method of Moments (MoM) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar method of Moments (MoM) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 24: Sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Komputasi Elektromagnetik: Metoda MoM dan FEM" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (FDTD memperbarui medan pada grid Yee langkah demi langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem model perangkat SPICE tersedia langsung dari pustaka pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kopling FDTD-SPICE menangani elemen nonlinear, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem metode elemen hingga bekerja di kawasan frekuensi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: komputasi Elektromagnetik: Metoda MoM dan FEM dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
