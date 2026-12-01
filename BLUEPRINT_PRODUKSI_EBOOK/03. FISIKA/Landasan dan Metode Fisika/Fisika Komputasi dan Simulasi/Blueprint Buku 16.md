<h1>Metode Numerik: Integrasi dan Diferensiasi</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> Metode Euler; Runge-Kutta 4th order; Simpson's rule; finite difference derivative; stability analysis. TIDAK membahas PDEs (dibahas di Buku 17 (Landasan dan Metode Fisika))</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini; Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); dimensi hitung terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem cabang Landasan dan Metode Fisika — peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem cabang ini: galat Monte Carlo menyusut sebanding 1/akar N. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem simetri kontinu berpasangan besaran kekal (Noether) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi dengan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); kerangka kerja terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem cabang Landasan dan Metode Fisika — peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem cabang ini: simetri kontinu berpasangan besaran kekal (Noether). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem velocity-Verlet menjaga energi dinamika molekular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi dengan pakem sistematik menggeser akurasi; acak menyebar presisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; kerangka kerja terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem cabang berikut: simetri kontinu berpasangan besaran kekal (Noether). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem sistematik menggeser akurasi; acak menyebar presisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; kerangka kerja terkait: Bayes: posterior sebanding likelihood kali prior</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem cabang Landasan dan Metode Fisika — peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem cabang ini: simetri kontinu berpasangan besaran kekal (Noether). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi dengan pakem sistematik menggeser akurasi; acak menyebar presisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; kerangka kerja terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem cabang Landasan dan Metode Fisika — peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem cabang ini: simetri kontinu berpasangan besaran kekal (Noether). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi untuk dipakai pada bab berikutnya, "Mekanisme di balik simpson's rule". Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: metode Numerik: Integrasi dan Diferensiasi dengan pakem galat Monte Carlo menyusut sebanding 1/akar N; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Mekanisme di balik simpson's rule</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui pengertian simpson's rule dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar simpson's rule; Bukti, data, dan contoh pendukung simpson's rule; Batas keabsahan dan kegagalan model simpson's rule. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik simpson's rule sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian simpson's rule dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian mekanisme di balik simpson's rule. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simpson's rule dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian simpson's rule dalam mekanisme di balik simpson's rule</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; kerangka kerja terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simpson's rule sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik simpson's rule. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simpson's rule diringkas oleh pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simpson's rule pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simpson's rule dari awal sampai akhir: rumusan soal, penerapan pakem simetri kontinu berpasangan besaran kekal (Noether) pada simpson's rule, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simpson's rule yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simpson's rule dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik simpson's rule dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, simpson's rule meletakkan bekal bagi seluruh rangkaian mekanisme di balik simpson's rule. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Bayes: posterior sebanding likelihood kali prior; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simpson's rule sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian mekanisme di balik simpson's rule. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok simpson's rule tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik simpson's rule</li>
    <li>Pokok hubungan dasar simpson's rule pada subbab ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpson's rule, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Pembaca dikenalkan pada kosakata pokoknya — simpson's rule — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik simpson's rule, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpson's rule.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpson's rule, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik simpson's rule yang memuat simpson's rule: diketahui dan ditanyakan ditulis lebih dulu, pakem galat Monte Carlo menyusut sebanding 1/akar N diterapkan pada simpson's rule baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpson's rule diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpson's rule, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik simpson's rule. Ruang subbab sebelumnya ("Pengertian simpson's rule dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian simpson's rule dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Popper falsifikasi berhadapan paradigma Kuhn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada simpson's rule ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian mekanisme di balik simpson's rule. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simpson's rule dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik simpson's rule</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung simpson's rule pada subbab ini</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); dimensi hitung terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simpson's rule dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Popper falsifikasi berhadapan paradigma Kuhn. Unsur istilah yang menyusunnya (simpson's rule) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik simpson's rule umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simpson's rule bertumpu pada pakem cabang ini: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simpson's rule dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik simpson's rule diambil kasus yang memuat simpson's rule, lalu simpson's rule dikerjakan mengikuti pakem simetri kontinu berpasangan besaran kekal (Noether) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simpson's rule dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simpson's rule harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik simpson's rule dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar simpson's rule") dan subbab berikutnya ("Batas keabsahan dan kegagalan model simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan mekanisme di balik simpson's rule dengan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian mekanisme di balik simpson's rule. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok simpson's rule tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik simpson's rule</li>
    <li>Pokok kegagalan model simpson's rule pada subbab ini</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; kerangka kerja terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpson's rule, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Pembaca dikenalkan pada kosakata pokoknya — simpson's rule — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik simpson's rule, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpson's rule.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpson's rule, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik simpson's rule yang memuat simpson's rule: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 diterapkan pada simpson's rule baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpson's rule diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpson's rule, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik simpson's rule. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung simpson's rule") dan subbab berikutnya ("Sejarah singkat pemahaman tentang simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem syarat CFL membatasi langkah waktu skema eksplisit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian mekanisme di balik simpson's rule. Pada akhir subbab, pembaca sanggup membedakan simpson's rule dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik simpson's rule.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang simpson's rule dalam mekanisme di balik simpson's rule</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simpson's rule sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Pembaca dikenalkan pada kosakata pokoknya — simpson's rule — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik simpson's rule, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simpson's rule diringkas oleh pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simpson's rule pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simpson's rule dari awal sampai akhir: rumusan soal, penerapan pakem sistematik menggeser akurasi; acak menyebar presisi pada simpson's rule, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simpson's rule yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simpson's rule dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik simpson's rule. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik simpson's rule untuk dipakai pada bab berikutnya, "Mekanisme di balik stability analysis". Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem simetri kontinu berpasangan besaran kekal (Noether); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simpson's rule sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Mekanisme di balik stability analysis</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui pengertian stability analysis dan kedudukannya dalam bab ini; Salah tafsir yang lazim mengenai stability analysis; Pertanyaan terbuka terkait stability analysis; Sejarah singkat pemahaman tentang stability analysis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik stability analysis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian stability analysis dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stability analysis secara tepat dalam rangkaian mekanisme di balik stability analysis. Pada akhir subbab, pembaca sanggup membedakan stability analysis dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik stability analysis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian stability analysis dalam mekanisme di balik stability analysis</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); dimensi hitung terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: stability analysis dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Pembaca dikenalkan pada kosakata pokoknya — stability analysis — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik stability analysis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada stability analysis bertumpu pada pakem cabang ini: syarat CFL membatasi langkah waktu skema eksplisit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal stability analysis dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik stability analysis diambil kasus yang memuat stability analysis, lalu stability analysis dikerjakan mengikuti pakem simetri kontinu berpasangan besaran kekal (Noether) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data stability analysis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga stability analysis harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik stability analysis. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai stability analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, stability analysis meletakkan bekal bagi seluruh rangkaian mekanisme di balik stability analysis. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai stability analysis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan mekanisme di balik stability analysis dengan pakem sistematik menggeser akurasi; acak menyebar presisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai stability analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stability analysis secara tepat dalam rangkaian mekanisme di balik stability analysis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai stability analysis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai stability analysis dalam mekanisme di balik stability analysis</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); kerangka kerja terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti stability analysis sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Pembaca dikenalkan pada kosakata pokoknya — stability analysis — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik stability analysis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur stability analysis diringkas oleh pakem cabang berikut: Bayes: posterior sebanding likelihood kali prior. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi stability analysis pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus stability analysis dari awal sampai akhir: rumusan soal, penerapan pakem velocity-Verlet menjaga energi dinamika molekular pada stability analysis, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data stability analysis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang stability analysis dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik stability analysis. Ruang subbab sebelumnya ("Pengertian stability analysis dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait stability analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian stability analysis dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, stability analysis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait stability analysis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil stability analysis sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada stability analysis rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik stability analysis. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Bayes: posterior sebanding likelihood kali prior, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait stability analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stability analysis secara tepat dalam rangkaian mekanisme di balik stability analysis. Pada akhir subbab, pembaca sanggup membedakan stability analysis dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik stability analysis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait stability analysis dalam mekanisme di balik stability analysis</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; kerangka kerja terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: stability analysis dipahami mengikuti pakem cabang Landasan dan Metode Fisika — integral kontur = 2 pi i kali jumlah residu (Cauchy). Pembaca dikenalkan pada kosakata pokoknya — stability analysis — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik stability analysis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada stability analysis bertumpu pada pakem cabang ini: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal stability analysis dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik stability analysis diambil kasus yang memuat stability analysis, lalu stability analysis dikerjakan mengikuti pakem sistematik menggeser akurasi; acak menyebar presisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data stability analysis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga stability analysis harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik stability analysis. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai stability analysis") dan subbab berikutnya ("Sejarah singkat pemahaman tentang stability analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai stability analysis" sebagai bekal masuk; tanpa bekal itu, stability analysis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang stability analysis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan mekanisme di balik stability analysis dengan pakem galat Monte Carlo menyusut sebanding 1/akar N; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang stability analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stability analysis secara tepat dalam rangkaian mekanisme di balik stability analysis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai stability analysis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang stability analysis dalam mekanisme di balik stability analysis</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; kerangka kerja terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti stability analysis sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Pembaca dikenalkan pada kosakata pokoknya — stability analysis — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik stability analysis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur stability analysis diringkas oleh pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi stability analysis pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus stability analysis dari awal sampai akhir: rumusan soal, penerapan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) pada stability analysis, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data stability analysis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang stability analysis dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik stability analysis. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait stability analysis") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan stability analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait stability analysis" sebagai bekal masuk; tanpa bekal itu, stability analysis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan stability analysis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Bayes: posterior sebanding likelihood kali prior; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil stability analysis sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan stability analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stability analysis secara tepat dalam rangkaian mekanisme di balik stability analysis. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil stability analysis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan stability analysis dalam mekanisme di balik stability analysis</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stability analysis, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Istilah penyusunnya — stability analysis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik stability analysis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stability analysis.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stability analysis, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik stability analysis yang memuat stability analysis: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 diterapkan pada stability analysis baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stability analysis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stability analysis, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik stability analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang stability analysis") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam stability analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang stability analysis" sebagai bekal masuk; tanpa bekal itu, stability analysis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam stability analysis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada stability analysis ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistematik menggeser akurasi; acak menyebar presisi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam stability analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stability analysis secara tepat dalam rangkaian mekanisme di balik stability analysis. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stability analysis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam stability analysis dalam mekanisme di balik stability analysis</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stability analysis, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Unsur istilah yang menyusunnya (stability analysis) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik stability analysis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stability analysis.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stability analysis, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik stability analysis yang memuat stability analysis: diketahui dan ditanyakan ditulis lebih dulu, pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) diterapkan pada stability analysis baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stability analysis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stability analysis, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik stability analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan stability analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan stability analysis" sebagai bekal masuk; tanpa bekal itu, stability analysis kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik stability analysis untuk dipakai pada bab berikutnya, "Studi kasus: finite difference derivative pada sistem nyata". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem simetri kontinu berpasangan besaran kekal (Noether) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Studi kasus: finite difference derivative pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui pengertian finite difference derivative dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model finite difference derivative; Salah tafsir yang lazim mengenai finite difference derivative; Teknik pengukuran yang terkait dengan finite difference derivative. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: finite difference derivative pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian finite difference derivative dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian studi kasus: finite difference derivative pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite difference derivative tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian finite difference derivative dalam studi kasus: finite difference derivative pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite difference derivative sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Unsur istilah yang menyusunnya (finite difference derivative) diurai lebih dulu, sebab kekeliruan pada studi kasus: finite difference derivative pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite difference derivative diringkas oleh pakem cabang berikut: Bayes: posterior sebanding likelihood kali prior. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite difference derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite difference derivative dari awal sampai akhir: rumusan soal, penerapan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) pada finite difference derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite difference derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite difference derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: finite difference derivative pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, finite difference derivative meletakkan bekal bagi seluruh rangkaian studi kasus: finite difference derivative pada sistem nyata. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model finite difference derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite difference derivative sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model finite difference derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian studi kasus: finite difference derivative pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite difference derivative tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: finite difference derivative pada sistem nyata</li>
    <li>Pokok kegagalan model finite difference derivative pada subbab ini</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; dimensi hitung terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite difference derivative, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Istilah penyusunnya — finite difference derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: finite difference derivative pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite difference derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite difference derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: finite difference derivative pada sistem nyata yang memuat finite difference derivative: diketahui dan ditanyakan ditulis lebih dulu, pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) diterapkan pada finite difference derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite difference derivative diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite difference derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: finite difference derivative pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian finite difference derivative dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian finite difference derivative dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, finite difference derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai finite difference derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Bayes: posterior sebanding likelihood kali prior dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai finite difference derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian studi kasus: finite difference derivative pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite difference derivative — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai finite difference derivative dalam studi kasus: finite difference derivative pada sistem nyata</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite difference derivative dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Bayes: posterior sebanding likelihood kali prior. Unsur istilah yang menyusunnya (finite difference derivative) diurai lebih dulu, sebab kekeliruan pada studi kasus: finite difference derivative pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite difference derivative bertumpu pada pakem cabang ini: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite difference derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: finite difference derivative pada sistem nyata diambil kasus yang memuat finite difference derivative, lalu finite difference derivative dikerjakan mengikuti pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite difference derivative dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite difference derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: finite difference derivative pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model finite difference derivative") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model finite difference derivative" sebagai bekal masuk; tanpa bekal itu, finite difference derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan finite difference derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan studi kasus: finite difference derivative pada sistem nyata dengan pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada finite difference derivative, kekeliruan khas pembaca adalah tertukar antara finite difference derivative dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan finite difference derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian studi kasus: finite difference derivative pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan finite difference derivative dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: finite difference derivative pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan finite difference derivative dalam studi kasus: finite difference derivative pada sistem nyata</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dimensi hitung terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite difference derivative, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Popper falsifikasi berhadapan paradigma Kuhn. Istilah penyusunnya — finite difference derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: finite difference derivative pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite difference derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite difference derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: finite difference derivative pada sistem nyata yang memuat finite difference derivative: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 diterapkan pada finite difference derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite difference derivative diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite difference derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: finite difference derivative pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai finite difference derivative") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai finite difference derivative" sebagai bekal masuk; tanpa bekal itu, finite difference derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam finite difference derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem syarat CFL membatasi langkah waktu skema eksplisit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada finite difference derivative ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam finite difference derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian studi kasus: finite difference derivative pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite difference derivative tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam finite difference derivative dalam studi kasus: finite difference derivative pada sistem nyata</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); dimensi hitung terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite difference derivative dipahami mengikuti pakem cabang Landasan dan Metode Fisika — integral kontur = 2 pi i kali jumlah residu (Cauchy). Istilah penyusunnya — finite difference derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: finite difference derivative pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite difference derivative bertumpu pada pakem cabang ini: galat Monte Carlo menyusut sebanding 1/akar N. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite difference derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: finite difference derivative pada sistem nyata diambil kasus yang memuat finite difference derivative, lalu finite difference derivative dikerjakan mengikuti pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite difference derivative dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite difference derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: finite difference derivative pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan finite difference derivative" sebagai bekal masuk; tanpa bekal itu, finite difference derivative kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: finite difference derivative pada sistem nyata untuk dipakai pada bab berikutnya, "Studi kasus: simpson's rule pada sistem nyata". Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan studi kasus: finite difference derivative pada sistem nyata dengan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Studi kasus: simpson's rule pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui besaran penentu dan hubungan dasar simpson's rule; Mekanisme simpson's rule langkah demi langkah; Bukti, data, dan contoh pendukung simpson's rule; Penerapan simpson's rule pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: simpson's rule pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian studi kasus: simpson's rule pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan simpson's rule dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: simpson's rule pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: simpson's rule pada sistem nyata</li>
    <li>Pokok hubungan dasar simpson's rule pada subbab ini</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simpson's rule dipahami mengikuti pakem cabang Landasan dan Metode Fisika — velocity-Verlet menjaga energi dinamika molekular. Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: simpson's rule pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simpson's rule bertumpu pada pakem cabang ini: syarat CFL membatasi langkah waktu skema eksplisit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simpson's rule dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: simpson's rule pada sistem nyata diambil kasus yang memuat simpson's rule, lalu simpson's rule dikerjakan mengikuti pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simpson's rule dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simpson's rule harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: simpson's rule pada sistem nyata. Ruang subbab berikutnya ("Mekanisme simpson's rule langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, simpson's rule meletakkan bekal bagi seluruh rangkaian studi kasus: simpson's rule pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme simpson's rule langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan studi kasus: simpson's rule pada sistem nyata dengan pakem sistematik menggeser akurasi; acak menyebar presisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada simpson's rule, kekeliruan khas pembaca adalah tertukar antara simpson's rule dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme simpson's rule langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian studi kasus: simpson's rule pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simpson's rule — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme simpson's rule langkah demi langkah dalam studi kasus: simpson's rule pada sistem nyata</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simpson's rule sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Unsur istilah yang menyusunnya (simpson's rule) diurai lebih dulu, sebab kekeliruan pada studi kasus: simpson's rule pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simpson's rule diringkas oleh pakem cabang berikut: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simpson's rule pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simpson's rule dari awal sampai akhir: rumusan soal, penerapan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 pada simpson's rule, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simpson's rule yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simpson's rule dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: simpson's rule pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar simpson's rule") dan subbab berikutnya ("Bukti, data, dan contoh pendukung simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem sistematik menggeser akurasi; acak menyebar presisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simpson's rule sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada simpson's rule rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: simpson's rule pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian studi kasus: simpson's rule pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simpson's rule dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: simpson's rule pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung simpson's rule pada subbab ini</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dimensi hitung terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpson's rule, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: simpson's rule pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpson's rule.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpson's rule, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: simpson's rule pada sistem nyata yang memuat simpson's rule: diketahui dan ditanyakan ditulis lebih dulu, pakem simetri kontinu berpasangan besaran kekal (Noether) diterapkan pada simpson's rule baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpson's rule diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpson's rule, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: simpson's rule pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme simpson's rule langkah demi langkah") dan subbab berikutnya ("Penerapan simpson's rule pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme simpson's rule langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan simpson's rule pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem galat Monte Carlo menyusut sebanding 1/akar N dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan simpson's rule pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian studi kasus: simpson's rule pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok simpson's rule tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan simpson's rule pada kasus nyata dalam studi kasus: simpson's rule pada sistem nyata</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simpson's rule dipahami mengikuti pakem cabang Landasan dan Metode Fisika — velocity-Verlet menjaga energi dinamika molekular. Pembaca dikenalkan pada kosakata pokoknya — simpson's rule — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: simpson's rule pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simpson's rule bertumpu pada pakem cabang ini: galat Monte Carlo menyusut sebanding 1/akar N. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simpson's rule dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: simpson's rule pada sistem nyata diambil kasus yang memuat simpson's rule, lalu simpson's rule dikerjakan mengikuti pakem syarat CFL membatasi langkah waktu skema eksplisit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simpson's rule dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simpson's rule harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: simpson's rule pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung simpson's rule") dan subbab berikutnya ("Batas keabsahan dan kegagalan model simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan studi kasus: simpson's rule pada sistem nyata dengan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada simpson's rule, kekeliruan khas pembaca adalah tertukar antara simpson's rule dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian studi kasus: simpson's rule pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan simpson's rule dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: simpson's rule pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: simpson's rule pada sistem nyata</li>
    <li>Pokok kegagalan model simpson's rule pada subbab ini</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simpson's rule dipahami mengikuti pakem cabang Landasan dan Metode Fisika — syarat CFL membatasi langkah waktu skema eksplisit. Unsur istilah yang menyusunnya (simpson's rule) diurai lebih dulu, sebab kekeliruan pada studi kasus: simpson's rule pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simpson's rule bertumpu pada pakem cabang ini: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simpson's rule dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: simpson's rule pada sistem nyata diambil kasus yang memuat simpson's rule, lalu simpson's rule dikerjakan mengikuti pakem velocity-Verlet menjaga energi dinamika molekular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simpson's rule dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simpson's rule harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: simpson's rule pada sistem nyata. Ruang subbab sebelumnya ("Penerapan simpson's rule pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan simpson's rule pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan studi kasus: simpson's rule pada sistem nyata dengan pakem Bayes: posterior sebanding likelihood kali prior; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian studi kasus: simpson's rule pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simpson's rule dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang simpson's rule dalam studi kasus: simpson's rule pada sistem nyata</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simpson's rule sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: galat Monte Carlo menyusut sebanding 1/akar N. Unsur istilah yang menyusunnya (simpson's rule) diurai lebih dulu, sebab kekeliruan pada studi kasus: simpson's rule pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simpson's rule diringkas oleh pakem cabang berikut: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simpson's rule pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simpson's rule dari awal sampai akhir: rumusan soal, penerapan pakem Popper falsifikasi berhadapan paradigma Kuhn pada simpson's rule, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simpson's rule yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simpson's rule dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: simpson's rule pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model simpson's rule") dan subbab berikutnya ("Sintesis sementara mengenai simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem simetri kontinu berpasangan besaran kekal (Noether); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simpson's rule sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian studi kasus: simpson's rule pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok simpson's rule tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai simpson's rule dalam studi kasus: simpson's rule pada sistem nyata</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpson's rule, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Pembaca dikenalkan pada kosakata pokoknya — simpson's rule — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: simpson's rule pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpson's rule.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpson's rule, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: simpson's rule pada sistem nyata yang memuat simpson's rule: diketahui dan ditanyakan ditulis lebih dulu, pakem galat Monte Carlo menyusut sebanding 1/akar N diterapkan pada simpson's rule baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpson's rule diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpson's rule, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: simpson's rule pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: simpson's rule pada sistem nyata untuk dipakai pada bab berikutnya, "Keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Bayes: posterior sebanding likelihood kali prior dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui pengertian runge-Kutta 4th order dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar runge-Kutta 4th order; Mekanisme runge-Kutta 4th order langkah demi langkah; Bukti, data, dan contoh pendukung runge-Kutta 4th order. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian runge-Kutta 4th order dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai runge-Kutta 4th order — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian runge-Kutta 4th order dalam keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dimensi hitung terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti runge-Kutta 4th order sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Popper falsifikasi berhadapan paradigma Kuhn. Pembaca dikenalkan pada kosakata pokoknya — runge-Kutta 4th order — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur runge-Kutta 4th order diringkas oleh pakem cabang berikut: integral kontur = 2 pi i kali jumlah residu (Cauchy). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi runge-Kutta 4th order pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus runge-Kutta 4th order dari awal sampai akhir: rumusan soal, penerapan pakem Bayes: posterior sebanding likelihood kali prior pada runge-Kutta 4th order, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data runge-Kutta 4th order yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang runge-Kutta 4th order dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, runge-Kutta 4th order meletakkan bekal bagi seluruh rangkaian keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil runge-Kutta 4th order sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan runge-Kutta 4th order dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar runge-Kutta 4th order pada subbab ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah runge-Kutta 4th order, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Istilah penyusunnya — runge-Kutta 4th order — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: velocity-Verlet menjaga energi dinamika molekular. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks runge-Kutta 4th order.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada runge-Kutta 4th order, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini yang memuat runge-Kutta 4th order: diketahui dan ditanyakan ditulis lebih dulu, pakem Popper falsifikasi berhadapan paradigma Kuhn diterapkan pada runge-Kutta 4th order baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada runge-Kutta 4th order diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada runge-Kutta 4th order, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian runge-Kutta 4th order dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme runge-Kutta 4th order langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian runge-Kutta 4th order dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme runge-Kutta 4th order langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem syarat CFL membatasi langkah waktu skema eksplisit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada runge-Kutta 4th order ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (velocity-Verlet menjaga energi dinamika molekular); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme runge-Kutta 4th order langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai runge-Kutta 4th order — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme runge-Kutta 4th order langkah demi langkah dalam keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; kerangka kerja terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti runge-Kutta 4th order sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: velocity-Verlet menjaga energi dinamika molekular. Unsur istilah yang menyusunnya (runge-Kutta 4th order) diurai lebih dulu, sebab kekeliruan pada keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur runge-Kutta 4th order diringkas oleh pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi runge-Kutta 4th order pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus runge-Kutta 4th order dari awal sampai akhir: rumusan soal, penerapan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) pada runge-Kutta 4th order, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data runge-Kutta 4th order yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang runge-Kutta 4th order dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar runge-Kutta 4th order") dan subbab berikutnya ("Bukti, data, dan contoh pendukung runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar runge-Kutta 4th order" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil runge-Kutta 4th order sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada runge-Kutta 4th order rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistematik menggeser akurasi; acak menyebar presisi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil runge-Kutta 4th order dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung runge-Kutta 4th order pada subbab ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti runge-Kutta 4th order sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Istilah penyusunnya — runge-Kutta 4th order — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur runge-Kutta 4th order diringkas oleh pakem cabang berikut: integral kontur = 2 pi i kali jumlah residu (Cauchy). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi runge-Kutta 4th order pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus runge-Kutta 4th order dari awal sampai akhir: rumusan soal, penerapan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) pada runge-Kutta 4th order, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data runge-Kutta 4th order yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang runge-Kutta 4th order dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme runge-Kutta 4th order langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme runge-Kutta 4th order langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem simetri kontinu berpasangan besaran kekal (Noether); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil runge-Kutta 4th order sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan runge-Kutta 4th order dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model runge-Kutta 4th order pada subbab ini</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; dimensi hitung terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah runge-Kutta 4th order, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Pembaca dikenalkan pada kosakata pokoknya — runge-Kutta 4th order — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks runge-Kutta 4th order.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada runge-Kutta 4th order, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini yang memuat runge-Kutta 4th order: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat CFL membatasi langkah waktu skema eksplisit diterapkan pada runge-Kutta 4th order baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada runge-Kutta 4th order diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada runge-Kutta 4th order, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung runge-Kutta 4th order") dan subbab berikutnya ("Pertanyaan terbuka terkait runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung runge-Kutta 4th order" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan runge-Kutta 4th order dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait runge-Kutta 4th order dalam keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah runge-Kutta 4th order, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Pembaca dikenalkan pada kosakata pokoknya — runge-Kutta 4th order — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks runge-Kutta 4th order.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada runge-Kutta 4th order, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini yang memuat runge-Kutta 4th order: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 diterapkan pada runge-Kutta 4th order baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada runge-Kutta 4th order diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada runge-Kutta 4th order, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model runge-Kutta 4th order") dan subbab berikutnya ("Sintesis sementara mengenai runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model runge-Kutta 4th order" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok runge-Kutta 4th order tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai runge-Kutta 4th order dalam keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dimensi hitung terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah runge-Kutta 4th order, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Unsur istilah yang menyusunnya (runge-Kutta 4th order) diurai lebih dulu, sebab kekeliruan pada keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks runge-Kutta 4th order.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada runge-Kutta 4th order, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini yang memuat runge-Kutta 4th order: diketahui dan ditanyakan ditulis lebih dulu, pakem Bayes: posterior sebanding likelihood kali prior diterapkan pada runge-Kutta 4th order baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada runge-Kutta 4th order diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada runge-Kutta 4th order, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait runge-Kutta 4th order" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan runge-Kutta 4th order dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan metode Euler". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem velocity-Verlet menjaga energi dinamika molekular dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Contoh penerapan gagasan metode Euler</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui pengertian metode Euler dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar metode Euler; Bukti, data, dan contoh pendukung metode Euler; Batas keabsahan dan kegagalan model metode Euler. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan metode Euler sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian metode Euler dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian contoh penerapan gagasan metode Euler. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode Euler tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian metode Euler dalam contoh penerapan gagasan metode Euler</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; kerangka kerja terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode Euler dipahami mengikuti pakem cabang Landasan dan Metode Fisika — galat Monte Carlo menyusut sebanding 1/akar N. Pembaca dikenalkan pada kosakata pokoknya — metode Euler — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan metode Euler, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode Euler bertumpu pada pakem cabang ini: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode Euler dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan metode Euler diambil kasus yang memuat metode Euler, lalu metode Euler dikerjakan mengikuti pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode Euler dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode Euler harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan metode Euler. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode Euler meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan metode Euler. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan metode Euler dengan pakem Bayes: posterior sebanding likelihood kali prior; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian contoh penerapan gagasan metode Euler. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode Euler — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan metode Euler</li>
    <li>Pokok hubungan dasar metode Euler pada subbab ini</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dimensi hitung terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode Euler dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Istilah penyusunnya — metode Euler — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan metode Euler. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode Euler bertumpu pada pakem cabang ini: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode Euler dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan metode Euler diambil kasus yang memuat metode Euler, lalu metode Euler dikerjakan mengikuti pakem sistematik menggeser akurasi; acak menyebar presisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode Euler dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode Euler harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan metode Euler dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian metode Euler dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian metode Euler dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan metode Euler dengan pakem simetri kontinu berpasangan besaran kekal (Noether); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metode Euler, kekeliruan khas pembaca adalah tertukar antara metode Euler dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian contoh penerapan gagasan metode Euler. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode Euler dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan metode Euler</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metode Euler pada subbab ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; kerangka kerja terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode Euler sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Popper falsifikasi berhadapan paradigma Kuhn. Pembaca dikenalkan pada kosakata pokoknya — metode Euler — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan metode Euler, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode Euler diringkas oleh pakem cabang berikut: Bayes: posterior sebanding likelihood kali prior. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode Euler pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode Euler dari awal sampai akhir: rumusan soal, penerapan pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 pada metode Euler, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode Euler yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode Euler dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan metode Euler. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metode Euler") dan subbab berikutnya ("Batas keabsahan dan kegagalan model metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metode Euler" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode Euler sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian contoh penerapan gagasan metode Euler. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode Euler tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan metode Euler</li>
    <li>Pokok kegagalan model metode Euler pada subbab ini</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; kerangka kerja terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode Euler sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Popper falsifikasi berhadapan paradigma Kuhn. Pembaca dikenalkan pada kosakata pokoknya — metode Euler — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan metode Euler, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode Euler diringkas oleh pakem cabang berikut: integral kontur = 2 pi i kali jumlah residu (Cauchy). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode Euler pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode Euler dari awal sampai akhir: rumusan soal, penerapan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 pada metode Euler, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode Euler yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode Euler dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan metode Euler. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metode Euler") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metode Euler" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem syarat CFL membatasi langkah waktu skema eksplisit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode Euler sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian contoh penerapan gagasan metode Euler. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode Euler — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metode Euler dalam contoh penerapan gagasan metode Euler</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; kerangka kerja terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode Euler dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Bayes: posterior sebanding likelihood kali prior. Pembaca dikenalkan pada kosakata pokoknya — metode Euler — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan metode Euler, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode Euler bertumpu pada pakem cabang ini: Popper falsifikasi berhadapan paradigma Kuhn. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode Euler dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan metode Euler diambil kasus yang memuat metode Euler, lalu metode Euler dikerjakan mengikuti pakem galat Monte Carlo menyusut sebanding 1/akar N sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode Euler dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode Euler harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan metode Euler. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model metode Euler" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan metode Euler untuk dipakai pada bab berikutnya, "Keterkaitan finite difference derivative dengan bahasan lain di buku ini". Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan metode Euler dengan pakem sistematik menggeser akurasi; acak menyebar presisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metode Euler, kekeliruan khas pembaca adalah tertukar antara metode Euler dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Keterkaitan finite difference derivative dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui pengertian finite difference derivative dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung finite difference derivative; Penerapan finite difference derivative pada kasus nyata; Batas keabsahan dan kegagalan model finite difference derivative. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan finite difference derivative dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian finite difference derivative dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian keterkaitan finite difference derivative dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite difference derivative — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian finite difference derivative dalam keterkaitan finite difference derivative dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; dimensi hitung terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite difference derivative, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Unsur istilah yang menyusunnya (finite difference derivative) diurai lebih dulu, sebab kekeliruan pada keterkaitan finite difference derivative dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: velocity-Verlet menjaga energi dinamika molekular. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite difference derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite difference derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan finite difference derivative dengan bahasan lain di buku ini yang memuat finite difference derivative: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 diterapkan pada finite difference derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite difference derivative diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite difference derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan finite difference derivative dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, finite difference derivative meletakkan bekal bagi seluruh rangkaian keterkaitan finite difference derivative dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung finite difference derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Popper falsifikasi berhadapan paradigma Kuhn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung finite difference derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian keterkaitan finite difference derivative dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite difference derivative tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan finite difference derivative dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung finite difference derivative pada subbab ini</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite difference derivative dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Pembaca dikenalkan pada kosakata pokoknya — finite difference derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan finite difference derivative dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite difference derivative bertumpu pada pakem cabang ini: galat Monte Carlo menyusut sebanding 1/akar N. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite difference derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan finite difference derivative dengan bahasan lain di buku ini diambil kasus yang memuat finite difference derivative, lalu finite difference derivative dikerjakan mengikuti pakem Bayes: posterior sebanding likelihood kali prior sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite difference derivative dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite difference derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan finite difference derivative dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian finite difference derivative dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan finite difference derivative pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian finite difference derivative dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, finite difference derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan finite difference derivative pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan keterkaitan finite difference derivative dengan bahasan lain di buku ini dengan pakem syarat CFL membatasi langkah waktu skema eksplisit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan finite difference derivative pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian keterkaitan finite difference derivative dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite difference derivative — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan finite difference derivative pada kasus nyata dalam keterkaitan finite difference derivative dengan bahasan lain di buku ini</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; kerangka kerja terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite difference derivative dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Istilah penyusunnya — finite difference derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan finite difference derivative dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite difference derivative bertumpu pada pakem cabang ini: Bayes: posterior sebanding likelihood kali prior. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite difference derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan finite difference derivative dengan bahasan lain di buku ini diambil kasus yang memuat finite difference derivative, lalu finite difference derivative dikerjakan mengikuti pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite difference derivative dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite difference derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan finite difference derivative dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung finite difference derivative") dan subbab berikutnya ("Batas keabsahan dan kegagalan model finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung finite difference derivative" sebagai bekal masuk; tanpa bekal itu, finite difference derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model finite difference derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan keterkaitan finite difference derivative dengan bahasan lain di buku ini dengan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada finite difference derivative, kekeliruan khas pembaca adalah tertukar antara finite difference derivative dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model finite difference derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian keterkaitan finite difference derivative dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite difference derivative — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan finite difference derivative dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model finite difference derivative pada subbab ini</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); kerangka kerja terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite difference derivative dipahami mengikuti pakem cabang Landasan dan Metode Fisika — integral kontur = 2 pi i kali jumlah residu (Cauchy). Pembaca dikenalkan pada kosakata pokoknya — finite difference derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan finite difference derivative dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite difference derivative bertumpu pada pakem cabang ini: syarat CFL membatasi langkah waktu skema eksplisit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite difference derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan finite difference derivative dengan bahasan lain di buku ini diambil kasus yang memuat finite difference derivative, lalu finite difference derivative dikerjakan mengikuti pakem galat Monte Carlo menyusut sebanding 1/akar N sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite difference derivative dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite difference derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan finite difference derivative dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan finite difference derivative pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan finite difference derivative pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, finite difference derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai finite difference derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan keterkaitan finite difference derivative dengan bahasan lain di buku ini dengan pakem Popper falsifikasi berhadapan paradigma Kuhn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai finite difference derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian keterkaitan finite difference derivative dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan finite difference derivative dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan finite difference derivative dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai finite difference derivative dalam keterkaitan finite difference derivative dengan bahasan lain di buku ini</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; kerangka kerja terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite difference derivative dipahami mengikuti pakem cabang Landasan dan Metode Fisika — galat Monte Carlo menyusut sebanding 1/akar N. Unsur istilah yang menyusunnya (finite difference derivative) diurai lebih dulu, sebab kekeliruan pada keterkaitan finite difference derivative dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite difference derivative bertumpu pada pakem cabang ini: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite difference derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan finite difference derivative dengan bahasan lain di buku ini diambil kasus yang memuat finite difference derivative, lalu finite difference derivative dikerjakan mengikuti pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite difference derivative dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite difference derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan finite difference derivative dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model finite difference derivative") dan subbab berikutnya ("Pertanyaan terbuka terkait finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model finite difference derivative" sebagai bekal masuk; tanpa bekal itu, finite difference derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait finite difference derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan keterkaitan finite difference derivative dengan bahasan lain di buku ini dengan pakem syarat CFL membatasi langkah waktu skema eksplisit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada finite difference derivative, kekeliruan khas pembaca adalah tertukar antara finite difference derivative dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait finite difference derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian keterkaitan finite difference derivative dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan finite difference derivative dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan finite difference derivative dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait finite difference derivative dalam keterkaitan finite difference derivative dengan bahasan lain di buku ini</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; kerangka kerja terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite difference derivative sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Popper falsifikasi berhadapan paradigma Kuhn. Pembaca dikenalkan pada kosakata pokoknya — finite difference derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan finite difference derivative dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite difference derivative diringkas oleh pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite difference derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite difference derivative dari awal sampai akhir: rumusan soal, penerapan pakem simetri kontinu berpasangan besaran kekal (Noether) pada finite difference derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite difference derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite difference derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan finite difference derivative dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai finite difference derivative") dan subbab berikutnya ("Sintesis sementara mengenai finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai finite difference derivative" sebagai bekal masuk; tanpa bekal itu, finite difference derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai finite difference derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite difference derivative sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai finite difference derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian keterkaitan finite difference derivative dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite difference derivative tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai finite difference derivative dalam keterkaitan finite difference derivative dengan bahasan lain di buku ini</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; kerangka kerja terkait: Bayes: posterior sebanding likelihood kali prior</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite difference derivative sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Unsur istilah yang menyusunnya (finite difference derivative) diurai lebih dulu, sebab kekeliruan pada keterkaitan finite difference derivative dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite difference derivative diringkas oleh pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite difference derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite difference derivative dari awal sampai akhir: rumusan soal, penerapan pakem velocity-Verlet menjaga energi dinamika molekular pada finite difference derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite difference derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite difference derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan finite difference derivative dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait finite difference derivative" sebagai bekal masuk; tanpa bekal itu, finite difference derivative kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan finite difference derivative dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Bukti dan data mengenai finite difference derivative". Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite difference derivative sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Bukti dan data mengenai finite difference derivative</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui mekanisme finite difference derivative langkah demi langkah; Pertanyaan terbuka terkait finite difference derivative; Sejarah singkat pemahaman tentang finite difference derivative; Teknik pengukuran yang terkait dengan finite difference derivative. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai finite difference derivative sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme finite difference derivative langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian bukti dan data mengenai finite difference derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite difference derivative tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme finite difference derivative langkah demi langkah dalam bukti dan data mengenai finite difference derivative</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; dimensi hitung terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite difference derivative sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Unsur istilah yang menyusunnya (finite difference derivative) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai finite difference derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite difference derivative diringkas oleh pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite difference derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite difference derivative dari awal sampai akhir: rumusan soal, penerapan pakem syarat CFL membatasi langkah waktu skema eksplisit pada finite difference derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite difference derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite difference derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai finite difference derivative. Ruang subbab berikutnya ("Pertanyaan terbuka terkait finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, finite difference derivative meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai finite difference derivative. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait finite difference derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Bayes: posterior sebanding likelihood kali prior; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite difference derivative sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada finite difference derivative rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai finite difference derivative. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait finite difference derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian bukti dan data mengenai finite difference derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite difference derivative tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait finite difference derivative dalam bukti dan data mengenai finite difference derivative</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite difference derivative dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Pembaca dikenalkan pada kosakata pokoknya — finite difference derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai finite difference derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite difference derivative bertumpu pada pakem cabang ini: sistematik menggeser akurasi; acak menyebar presisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite difference derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai finite difference derivative diambil kasus yang memuat finite difference derivative, lalu finite difference derivative dikerjakan mengikuti pakem syarat CFL membatasi langkah waktu skema eksplisit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite difference derivative dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite difference derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai finite difference derivative. Ruang subbab sebelumnya ("Mekanisme finite difference derivative langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme finite difference derivative langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, finite difference derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang finite difference derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai finite difference derivative dengan pakem Popper falsifikasi berhadapan paradigma Kuhn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang finite difference derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian bukti dan data mengenai finite difference derivative. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite difference derivative — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang finite difference derivative dalam bukti dan data mengenai finite difference derivative</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite difference derivative sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Unsur istilah yang menyusunnya (finite difference derivative) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai finite difference derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite difference derivative diringkas oleh pakem cabang berikut: integral kontur = 2 pi i kali jumlah residu (Cauchy). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite difference derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite difference derivative dari awal sampai akhir: rumusan soal, penerapan pakem sistematik menggeser akurasi; acak menyebar presisi pada finite difference derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite difference derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite difference derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai finite difference derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait finite difference derivative") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait finite difference derivative" sebagai bekal masuk; tanpa bekal itu, finite difference derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan finite difference derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite difference derivative sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan finite difference derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian bukti dan data mengenai finite difference derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil finite difference derivative dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan finite difference derivative dalam bukti dan data mengenai finite difference derivative</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; kerangka kerja terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite difference derivative, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Unsur istilah yang menyusunnya (finite difference derivative) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai finite difference derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite difference derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite difference derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai finite difference derivative yang memuat finite difference derivative: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 diterapkan pada finite difference derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite difference derivative diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite difference derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai finite difference derivative. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang finite difference derivative") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang finite difference derivative" sebagai bekal masuk; tanpa bekal itu, finite difference derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam finite difference derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada finite difference derivative ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam finite difference derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian bukti dan data mengenai finite difference derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil finite difference derivative dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam finite difference derivative dalam bukti dan data mengenai finite difference derivative</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite difference derivative dipahami mengikuti pakem cabang Landasan dan Metode Fisika — integral kontur = 2 pi i kali jumlah residu (Cauchy). Istilah penyusunnya — finite difference derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai finite difference derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite difference derivative bertumpu pada pakem cabang ini: galat Monte Carlo menyusut sebanding 1/akar N. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite difference derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai finite difference derivative diambil kasus yang memuat finite difference derivative, lalu finite difference derivative dikerjakan mengikuti pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite difference derivative dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite difference derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai finite difference derivative. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan finite difference derivative") dan subbab berikutnya ("Sintesis sementara mengenai finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan finite difference derivative" sebagai bekal masuk; tanpa bekal itu, finite difference derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai finite difference derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai finite difference derivative dengan pakem syarat CFL membatasi langkah waktu skema eksplisit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai finite difference derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite difference derivative secara tepat dalam rangkaian bukti dan data mengenai finite difference derivative. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite difference derivative — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai finite difference derivative dalam bukti dan data mengenai finite difference derivative</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite difference derivative sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Istilah penyusunnya — finite difference derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai finite difference derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite difference derivative diringkas oleh pakem cabang berikut: integral kontur = 2 pi i kali jumlah residu (Cauchy). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite difference derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite difference derivative dari awal sampai akhir: rumusan soal, penerapan pakem sistematik menggeser akurasi; acak menyebar presisi pada finite difference derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite difference derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite difference derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai finite difference derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam finite difference derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam finite difference derivative" sebagai bekal masuk; tanpa bekal itu, finite difference derivative kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai finite difference derivative untuk dipakai pada bab berikutnya, "Bukti dan data mengenai runge-Kutta 4th order". Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite difference derivative sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Bukti dan data mengenai runge-Kutta 4th order</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui pengertian runge-Kutta 4th order dan kedudukannya dalam bab ini; Mekanisme runge-Kutta 4th order langkah demi langkah; Penerapan runge-Kutta 4th order pada kasus nyata; Salah tafsir yang lazim mengenai runge-Kutta 4th order. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai runge-Kutta 4th order sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian runge-Kutta 4th order dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian bukti dan data mengenai runge-Kutta 4th order. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai runge-Kutta 4th order — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian runge-Kutta 4th order dalam bukti dan data mengenai runge-Kutta 4th order</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti runge-Kutta 4th order sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Pembaca dikenalkan pada kosakata pokoknya — runge-Kutta 4th order — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai runge-Kutta 4th order, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur runge-Kutta 4th order diringkas oleh pakem cabang berikut: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi runge-Kutta 4th order pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus runge-Kutta 4th order dari awal sampai akhir: rumusan soal, penerapan pakem simetri kontinu berpasangan besaran kekal (Noether) pada runge-Kutta 4th order, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data runge-Kutta 4th order yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang runge-Kutta 4th order dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai runge-Kutta 4th order dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme runge-Kutta 4th order langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, runge-Kutta 4th order meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai runge-Kutta 4th order. Ke depan, hasilnya diteruskan ke "Mekanisme runge-Kutta 4th order langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem galat Monte Carlo menyusut sebanding 1/akar N; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil runge-Kutta 4th order sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme runge-Kutta 4th order langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian bukti dan data mengenai runge-Kutta 4th order. Pada akhir subbab, pembaca sanggup membedakan runge-Kutta 4th order dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai runge-Kutta 4th order.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme runge-Kutta 4th order langkah demi langkah dalam bukti dan data mengenai runge-Kutta 4th order</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; kerangka kerja terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti runge-Kutta 4th order sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Popper falsifikasi berhadapan paradigma Kuhn. Pembaca dikenalkan pada kosakata pokoknya — runge-Kutta 4th order — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai runge-Kutta 4th order, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur runge-Kutta 4th order diringkas oleh pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi runge-Kutta 4th order pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus runge-Kutta 4th order dari awal sampai akhir: rumusan soal, penerapan pakem galat Monte Carlo menyusut sebanding 1/akar N pada runge-Kutta 4th order, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data runge-Kutta 4th order yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang runge-Kutta 4th order dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai runge-Kutta 4th order. Ruang subbab sebelumnya ("Pengertian runge-Kutta 4th order dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan runge-Kutta 4th order pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian runge-Kutta 4th order dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan runge-Kutta 4th order pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil runge-Kutta 4th order sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada runge-Kutta 4th order rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai runge-Kutta 4th order. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan runge-Kutta 4th order pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian bukti dan data mengenai runge-Kutta 4th order. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil runge-Kutta 4th order dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan runge-Kutta 4th order pada kasus nyata dalam bukti dan data mengenai runge-Kutta 4th order</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti runge-Kutta 4th order sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Unsur istilah yang menyusunnya (runge-Kutta 4th order) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai runge-Kutta 4th order umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur runge-Kutta 4th order diringkas oleh pakem cabang berikut: syarat CFL membatasi langkah waktu skema eksplisit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi runge-Kutta 4th order pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus runge-Kutta 4th order dari awal sampai akhir: rumusan soal, penerapan pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 pada runge-Kutta 4th order, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data runge-Kutta 4th order yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang runge-Kutta 4th order dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai runge-Kutta 4th order dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme runge-Kutta 4th order langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme runge-Kutta 4th order langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil runge-Kutta 4th order sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada runge-Kutta 4th order rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai runge-Kutta 4th order. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem syarat CFL membatasi langkah waktu skema eksplisit, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian bukti dan data mengenai runge-Kutta 4th order. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil runge-Kutta 4th order dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai runge-Kutta 4th order dalam bukti dan data mengenai runge-Kutta 4th order</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; kerangka kerja terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti runge-Kutta 4th order sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Istilah penyusunnya — runge-Kutta 4th order — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai runge-Kutta 4th order. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur runge-Kutta 4th order diringkas oleh pakem cabang berikut: velocity-Verlet menjaga energi dinamika molekular. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi runge-Kutta 4th order pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus runge-Kutta 4th order dari awal sampai akhir: rumusan soal, penerapan pakem Bayes: posterior sebanding likelihood kali prior pada runge-Kutta 4th order, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data runge-Kutta 4th order yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang runge-Kutta 4th order dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai runge-Kutta 4th order. Ruang subbab sebelumnya ("Penerapan runge-Kutta 4th order pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan runge-Kutta 4th order pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil runge-Kutta 4th order sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada runge-Kutta 4th order rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai runge-Kutta 4th order. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem velocity-Verlet menjaga energi dinamika molekular, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian bukti dan data mengenai runge-Kutta 4th order. Pada akhir subbab, pembaca sanggup membedakan runge-Kutta 4th order dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai runge-Kutta 4th order.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait runge-Kutta 4th order dalam bukti dan data mengenai runge-Kutta 4th order</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; kerangka kerja terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah runge-Kutta 4th order, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Pembaca dikenalkan pada kosakata pokoknya — runge-Kutta 4th order — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai runge-Kutta 4th order, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks runge-Kutta 4th order.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada runge-Kutta 4th order, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai runge-Kutta 4th order yang memuat runge-Kutta 4th order: diketahui dan ditanyakan ditulis lebih dulu, pakem Popper falsifikasi berhadapan paradigma Kuhn diterapkan pada runge-Kutta 4th order baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada runge-Kutta 4th order diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada runge-Kutta 4th order, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai runge-Kutta 4th order. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai runge-Kutta 4th order") dan subbab berikutnya ("Sejarah singkat pemahaman tentang runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai runge-Kutta 4th order" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem velocity-Verlet menjaga energi dinamika molekular dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian bukti dan data mengenai runge-Kutta 4th order. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok runge-Kutta 4th order tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang runge-Kutta 4th order dalam bukti dan data mengenai runge-Kutta 4th order</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); kerangka kerja terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: runge-Kutta 4th order dipahami mengikuti pakem cabang Landasan dan Metode Fisika — syarat CFL membatasi langkah waktu skema eksplisit. Unsur istilah yang menyusunnya (runge-Kutta 4th order) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai runge-Kutta 4th order umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada runge-Kutta 4th order bertumpu pada pakem cabang ini: velocity-Verlet menjaga energi dinamika molekular. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal runge-Kutta 4th order dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai runge-Kutta 4th order diambil kasus yang memuat runge-Kutta 4th order, lalu runge-Kutta 4th order dikerjakan mengikuti pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data runge-Kutta 4th order dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga runge-Kutta 4th order harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai runge-Kutta 4th order dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait runge-Kutta 4th order") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait runge-Kutta 4th order" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai runge-Kutta 4th order dengan pakem Popper falsifikasi berhadapan paradigma Kuhn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian bukti dan data mengenai runge-Kutta 4th order. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil runge-Kutta 4th order dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan runge-Kutta 4th order dalam bukti dan data mengenai runge-Kutta 4th order</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: runge-Kutta 4th order dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Bayes: posterior sebanding likelihood kali prior. Pembaca dikenalkan pada kosakata pokoknya — runge-Kutta 4th order — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai runge-Kutta 4th order, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada runge-Kutta 4th order bertumpu pada pakem cabang ini: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal runge-Kutta 4th order dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai runge-Kutta 4th order diambil kasus yang memuat runge-Kutta 4th order, lalu runge-Kutta 4th order dikerjakan mengikuti pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data runge-Kutta 4th order dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga runge-Kutta 4th order harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai runge-Kutta 4th order dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang runge-Kutta 4th order" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai runge-Kutta 4th order untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang runge-Kutta 4th order". Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai runge-Kutta 4th order dengan pakem galat Monte Carlo menyusut sebanding 1/akar N; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada runge-Kutta 4th order, kekeliruan khas pembaca adalah tertukar antara runge-Kutta 4th order dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Batas keabsahan uraian tentang runge-Kutta 4th order</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui besaran penentu dan hubungan dasar runge-Kutta 4th order; Mekanisme runge-Kutta 4th order langkah demi langkah; Penerapan runge-Kutta 4th order pada kasus nyata; Pertanyaan terbuka terkait runge-Kutta 4th order. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang runge-Kutta 4th order sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian batas keabsahan uraian tentang runge-Kutta 4th order. Pada akhir subbab, pembaca sanggup membedakan runge-Kutta 4th order dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang runge-Kutta 4th order.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang runge-Kutta 4th order</li>
    <li>Pokok hubungan dasar runge-Kutta 4th order pada subbab ini</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: runge-Kutta 4th order dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Popper falsifikasi berhadapan paradigma Kuhn. Unsur istilah yang menyusunnya (runge-Kutta 4th order) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang runge-Kutta 4th order umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada runge-Kutta 4th order bertumpu pada pakem cabang ini: velocity-Verlet menjaga energi dinamika molekular. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal runge-Kutta 4th order dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang runge-Kutta 4th order diambil kasus yang memuat runge-Kutta 4th order, lalu runge-Kutta 4th order dikerjakan mengikuti pakem Bayes: posterior sebanding likelihood kali prior sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data runge-Kutta 4th order dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga runge-Kutta 4th order harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang runge-Kutta 4th order. Ruang subbab berikutnya ("Mekanisme runge-Kutta 4th order langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, runge-Kutta 4th order meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang runge-Kutta 4th order. Ke depan, hasilnya diteruskan ke "Mekanisme runge-Kutta 4th order langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang runge-Kutta 4th order dengan pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada runge-Kutta 4th order, kekeliruan khas pembaca adalah tertukar antara runge-Kutta 4th order dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme runge-Kutta 4th order langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian batas keabsahan uraian tentang runge-Kutta 4th order. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai runge-Kutta 4th order — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme runge-Kutta 4th order langkah demi langkah dalam batas keabsahan uraian tentang runge-Kutta 4th order</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; kerangka kerja terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah runge-Kutta 4th order, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Istilah penyusunnya — runge-Kutta 4th order — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang runge-Kutta 4th order. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bayes: posterior sebanding likelihood kali prior. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks runge-Kutta 4th order.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada runge-Kutta 4th order, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang runge-Kutta 4th order yang memuat runge-Kutta 4th order: diketahui dan ditanyakan ditulis lebih dulu, pakem sistematik menggeser akurasi; acak menyebar presisi diterapkan pada runge-Kutta 4th order baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada runge-Kutta 4th order diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada runge-Kutta 4th order, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang runge-Kutta 4th order. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar runge-Kutta 4th order") dan subbab berikutnya ("Penerapan runge-Kutta 4th order pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar runge-Kutta 4th order" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan runge-Kutta 4th order pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada runge-Kutta 4th order ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bayes: posterior sebanding likelihood kali prior); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan runge-Kutta 4th order pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian batas keabsahan uraian tentang runge-Kutta 4th order. Pada akhir subbab, pembaca sanggup membedakan runge-Kutta 4th order dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang runge-Kutta 4th order.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan runge-Kutta 4th order pada kasus nyata dalam batas keabsahan uraian tentang runge-Kutta 4th order</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: runge-Kutta 4th order dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Istilah penyusunnya — runge-Kutta 4th order — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang runge-Kutta 4th order. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada runge-Kutta 4th order bertumpu pada pakem cabang ini: Bayes: posterior sebanding likelihood kali prior. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal runge-Kutta 4th order dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang runge-Kutta 4th order diambil kasus yang memuat runge-Kutta 4th order, lalu runge-Kutta 4th order dikerjakan mengikuti pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data runge-Kutta 4th order dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga runge-Kutta 4th order harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang runge-Kutta 4th order. Ruang subbab sebelumnya ("Mekanisme runge-Kutta 4th order langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme runge-Kutta 4th order langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang runge-Kutta 4th order dengan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada runge-Kutta 4th order, kekeliruan khas pembaca adalah tertukar antara runge-Kutta 4th order dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian batas keabsahan uraian tentang runge-Kutta 4th order. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok runge-Kutta 4th order tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait runge-Kutta 4th order dalam batas keabsahan uraian tentang runge-Kutta 4th order</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; kerangka kerja terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: runge-Kutta 4th order dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Unsur istilah yang menyusunnya (runge-Kutta 4th order) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang runge-Kutta 4th order umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada runge-Kutta 4th order bertumpu pada pakem cabang ini: Popper falsifikasi berhadapan paradigma Kuhn. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal runge-Kutta 4th order dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang runge-Kutta 4th order diambil kasus yang memuat runge-Kutta 4th order, lalu runge-Kutta 4th order dikerjakan mengikuti pakem simetri kontinu berpasangan besaran kekal (Noether) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data runge-Kutta 4th order dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga runge-Kutta 4th order harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang runge-Kutta 4th order. Ruang subbab sebelumnya ("Penerapan runge-Kutta 4th order pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan runge-Kutta 4th order pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang runge-Kutta 4th order dengan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian batas keabsahan uraian tentang runge-Kutta 4th order. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil runge-Kutta 4th order dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai runge-Kutta 4th order dalam batas keabsahan uraian tentang runge-Kutta 4th order</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; kerangka kerja terkait: Bayes: posterior sebanding likelihood kali prior</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: runge-Kutta 4th order dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Unsur istilah yang menyusunnya (runge-Kutta 4th order) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang runge-Kutta 4th order umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada runge-Kutta 4th order bertumpu pada pakem cabang ini: velocity-Verlet menjaga energi dinamika molekular. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal runge-Kutta 4th order dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang runge-Kutta 4th order diambil kasus yang memuat runge-Kutta 4th order, lalu runge-Kutta 4th order dikerjakan mengikuti pakem syarat CFL membatasi langkah waktu skema eksplisit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data runge-Kutta 4th order dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga runge-Kutta 4th order harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang runge-Kutta 4th order. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait runge-Kutta 4th order" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang runge-Kutta 4th order untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan stability analysis". Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang runge-Kutta 4th order dengan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Contoh penerapan gagasan stability analysis</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui bukti, data, dan contoh pendukung stability analysis; Penerapan stability analysis pada kasus nyata; Salah tafsir yang lazim mengenai stability analysis; Teknik pengukuran yang terkait dengan stability analysis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan stability analysis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung stability analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stability analysis secara tepat dalam rangkaian contoh penerapan gagasan stability analysis. Pada akhir subbab, pembaca sanggup membedakan stability analysis dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan stability analysis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan stability analysis</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung stability analysis pada subbab ini</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: stability analysis dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Popper falsifikasi berhadapan paradigma Kuhn. Unsur istilah yang menyusunnya (stability analysis) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan stability analysis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada stability analysis bertumpu pada pakem cabang ini: galat Monte Carlo menyusut sebanding 1/akar N. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal stability analysis dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan stability analysis diambil kasus yang memuat stability analysis, lalu stability analysis dikerjakan mengikuti pakem Bayes: posterior sebanding likelihood kali prior sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data stability analysis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga stability analysis harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan stability analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan stability analysis pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, stability analysis meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan stability analysis. Ke depan, hasilnya diteruskan ke "Penerapan stability analysis pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan stability analysis dengan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan stability analysis pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stability analysis secara tepat dalam rangkaian contoh penerapan gagasan stability analysis. Pada akhir subbab, pembaca sanggup membedakan stability analysis dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan stability analysis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan stability analysis pada kasus nyata dalam contoh penerapan gagasan stability analysis</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stability analysis, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Unsur istilah yang menyusunnya (stability analysis) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan stability analysis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stability analysis.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stability analysis, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan stability analysis yang memuat stability analysis: diketahui dan ditanyakan ditulis lebih dulu, pakem sistematik menggeser akurasi; acak menyebar presisi diterapkan pada stability analysis baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stability analysis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stability analysis, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan stability analysis. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung stability analysis") dan subbab berikutnya ("Salah tafsir yang lazim mengenai stability analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung stability analysis" sebagai bekal masuk; tanpa bekal itu, stability analysis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai stability analysis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem velocity-Verlet menjaga energi dinamika molekular dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada stability analysis ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Popper falsifikasi berhadapan paradigma Kuhn); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai stability analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stability analysis secara tepat dalam rangkaian contoh penerapan gagasan stability analysis. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil stability analysis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai stability analysis dalam contoh penerapan gagasan stability analysis</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti stability analysis sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Istilah penyusunnya — stability analysis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan stability analysis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur stability analysis diringkas oleh pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi stability analysis pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus stability analysis dari awal sampai akhir: rumusan soal, penerapan pakem sistematik menggeser akurasi; acak menyebar presisi pada stability analysis, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data stability analysis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang stability analysis dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan stability analysis. Ruang subbab sebelumnya ("Penerapan stability analysis pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan stability analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan stability analysis pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, stability analysis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan stability analysis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem integral kontur = 2 pi i kali jumlah residu (Cauchy); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil stability analysis sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada stability analysis rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan stability analysis. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem galat Monte Carlo menyusut sebanding 1/akar N, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan stability analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stability analysis secara tepat dalam rangkaian contoh penerapan gagasan stability analysis. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stability analysis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan stability analysis dalam contoh penerapan gagasan stability analysis</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stability analysis, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: velocity-Verlet menjaga energi dinamika molekular. Istilah penyusunnya — stability analysis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan stability analysis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stability analysis.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stability analysis, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan stability analysis yang memuat stability analysis: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 diterapkan pada stability analysis baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stability analysis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stability analysis, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan stability analysis. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai stability analysis") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam stability analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai stability analysis" sebagai bekal masuk; tanpa bekal itu, stability analysis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam stability analysis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem galat Monte Carlo menyusut sebanding 1/akar N dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada stability analysis ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam stability analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stability analysis secara tepat dalam rangkaian contoh penerapan gagasan stability analysis. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stability analysis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam stability analysis dalam contoh penerapan gagasan stability analysis</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; dimensi hitung terkait: Bayes: posterior sebanding likelihood kali prior</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stability analysis, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Istilah penyusunnya — stability analysis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan stability analysis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stability analysis.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stability analysis, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan stability analysis yang memuat stability analysis: diketahui dan ditanyakan ditulis lebih dulu, pakem Popper falsifikasi berhadapan paradigma Kuhn diterapkan pada stability analysis baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stability analysis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stability analysis, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan stability analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan stability analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan stability analysis" sebagai bekal masuk; tanpa bekal itu, stability analysis kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan stability analysis untuk dipakai pada bab berikutnya, "Mekanisme di balik metode Euler". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Mekanisme di balik metode Euler</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui pengertian metode Euler dan kedudukannya dalam bab ini; Mekanisme metode Euler langkah demi langkah; Bukti, data, dan contoh pendukung metode Euler; Penerapan metode Euler pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik metode Euler sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian metode Euler dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian mekanisme di balik metode Euler. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode Euler tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian metode Euler dalam mekanisme di balik metode Euler</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; kerangka kerja terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode Euler dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Pembaca dikenalkan pada kosakata pokoknya — metode Euler — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik metode Euler, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode Euler bertumpu pada pakem cabang ini: simetri kontinu berpasangan besaran kekal (Noether). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode Euler dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik metode Euler diambil kasus yang memuat metode Euler, lalu metode Euler dikerjakan mengikuti pakem galat Monte Carlo menyusut sebanding 1/akar N sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode Euler dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode Euler harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik metode Euler dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme metode Euler langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode Euler meletakkan bekal bagi seluruh rangkaian mekanisme di balik metode Euler. Ke depan, hasilnya diteruskan ke "Mekanisme metode Euler langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan mekanisme di balik metode Euler dengan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme metode Euler langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian mekanisme di balik metode Euler. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode Euler dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metode Euler langkah demi langkah dalam mekanisme di balik metode Euler</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode Euler sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: galat Monte Carlo menyusut sebanding 1/akar N. Unsur istilah yang menyusunnya (metode Euler) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik metode Euler umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode Euler diringkas oleh pakem cabang berikut: simetri kontinu berpasangan besaran kekal (Noether). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode Euler pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode Euler dari awal sampai akhir: rumusan soal, penerapan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 pada metode Euler, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode Euler yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode Euler dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik metode Euler. Ruang subbab sebelumnya ("Pengertian metode Euler dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian metode Euler dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode Euler sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metode Euler rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik metode Euler. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem simetri kontinu berpasangan besaran kekal (Noether), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian mekanisme di balik metode Euler. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode Euler dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik metode Euler</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metode Euler pada subbab ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; kerangka kerja terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode Euler dipahami mengikuti pakem cabang Landasan dan Metode Fisika — velocity-Verlet menjaga energi dinamika molekular. Istilah penyusunnya — metode Euler — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik metode Euler. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode Euler bertumpu pada pakem cabang ini: syarat CFL membatasi langkah waktu skema eksplisit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode Euler dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik metode Euler diambil kasus yang memuat metode Euler, lalu metode Euler dikerjakan mengikuti pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode Euler dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode Euler harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik metode Euler dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme metode Euler langkah demi langkah") dan subbab berikutnya ("Penerapan metode Euler pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme metode Euler langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan metode Euler pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan mekanisme di balik metode Euler dengan pakem sistematik menggeser akurasi; acak menyebar presisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan metode Euler pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian mekanisme di balik metode Euler. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode Euler dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan metode Euler pada kasus nyata dalam mekanisme di balik metode Euler</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode Euler sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Unsur istilah yang menyusunnya (metode Euler) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik metode Euler umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode Euler diringkas oleh pakem cabang berikut: simetri kontinu berpasangan besaran kekal (Noether). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode Euler pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode Euler dari awal sampai akhir: rumusan soal, penerapan pakem velocity-Verlet menjaga energi dinamika molekular pada metode Euler, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode Euler yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode Euler dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metode Euler. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metode Euler") dan subbab berikutnya ("Batas keabsahan dan kegagalan model metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metode Euler" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem galat Monte Carlo menyusut sebanding 1/akar N; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode Euler sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metode Euler rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik metode Euler. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem simetri kontinu berpasangan besaran kekal (Noether), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian mekanisme di balik metode Euler. Pada akhir subbab, pembaca sanggup membedakan metode Euler dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik metode Euler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik metode Euler</li>
    <li>Pokok kegagalan model metode Euler pada subbab ini</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; kerangka kerja terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode Euler, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Istilah penyusunnya — metode Euler — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik metode Euler. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode Euler.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode Euler, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik metode Euler yang memuat metode Euler: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 diterapkan pada metode Euler baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode Euler diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode Euler, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metode Euler. Ruang subbab sebelumnya ("Penerapan metode Euler pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan metode Euler pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem galat Monte Carlo menyusut sebanding 1/akar N dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian mekanisme di balik metode Euler. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode Euler tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metode Euler dalam mekanisme di balik metode Euler</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; kerangka kerja terkait: Bayes: posterior sebanding likelihood kali prior</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode Euler, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Pembaca dikenalkan pada kosakata pokoknya — metode Euler — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik metode Euler, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: velocity-Verlet menjaga energi dinamika molekular. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode Euler.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode Euler, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik metode Euler yang memuat metode Euler: diketahui dan ditanyakan ditulis lebih dulu, pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) diterapkan pada metode Euler baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode Euler diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode Euler, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik metode Euler dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metode Euler") dan subbab berikutnya ("Sintesis sementara mengenai metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model metode Euler" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian mekanisme di balik metode Euler. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode Euler tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metode Euler dalam mekanisme di balik metode Euler</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode Euler sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Istilah penyusunnya — metode Euler — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik metode Euler. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode Euler diringkas oleh pakem cabang berikut: Bayes: posterior sebanding likelihood kali prior. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode Euler pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode Euler dari awal sampai akhir: rumusan soal, penerapan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) pada metode Euler, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode Euler yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode Euler dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik metode Euler. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang metode Euler" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik metode Euler untuk dipakai pada bab berikutnya, "Simpson's rule". Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode Euler sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Simpson's rule</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui pengertian simpson's rule dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung simpson's rule; Pertanyaan terbuka terkait simpson's rule; Perbandingan dengan pendekatan lain dalam simpson's rule. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan simpson's rule sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian simpson's rule dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian simpson's rule. Pada akhir subbab, pembaca sanggup membedakan simpson's rule dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam simpson's rule.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian simpson's rule dalam simpson's rule</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simpson's rule dipahami mengikuti pakem cabang Landasan dan Metode Fisika — peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam simpson's rule. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simpson's rule bertumpu pada pakem cabang ini: Bayes: posterior sebanding likelihood kali prior. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simpson's rule dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi simpson's rule diambil kasus yang memuat simpson's rule, lalu simpson's rule dikerjakan mengikuti pakem sistematik menggeser akurasi; acak menyebar presisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simpson's rule dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simpson's rule harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam simpson's rule. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, simpson's rule meletakkan bekal bagi seluruh rangkaian simpson's rule. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan simpson's rule dengan pakem simetri kontinu berpasangan besaran kekal (Noether); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian simpson's rule. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simpson's rule — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam simpson's rule</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung simpson's rule pada subbab ini</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; dimensi hitung terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpson's rule, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Pembaca dikenalkan pada kosakata pokoknya — simpson's rule — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di simpson's rule, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: simetri kontinu berpasangan besaran kekal (Noether). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpson's rule.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpson's rule, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang simpson's rule yang memuat simpson's rule: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat CFL membatasi langkah waktu skema eksplisit diterapkan pada simpson's rule baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpson's rule diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpson's rule, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam simpson's rule. Ruang subbab sebelumnya ("Pengertian simpson's rule dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian simpson's rule dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem galat Monte Carlo menyusut sebanding 1/akar N dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian simpson's rule. Pada akhir subbab, pembaca sanggup membedakan simpson's rule dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam simpson's rule.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait simpson's rule dalam simpson's rule</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; kerangka kerja terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpson's rule, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Popper falsifikasi berhadapan paradigma Kuhn. Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam simpson's rule. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpson's rule.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpson's rule, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang simpson's rule yang memuat simpson's rule: diketahui dan ditanyakan ditulis lebih dulu, pakem simetri kontinu berpasangan besaran kekal (Noether) diterapkan pada simpson's rule baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpson's rule diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpson's rule, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam simpson's rule. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung simpson's rule") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian simpson's rule. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simpson's rule — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam simpson's rule dalam simpson's rule</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simpson's rule dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Popper falsifikasi berhadapan paradigma Kuhn. Pembaca dikenalkan pada kosakata pokoknya — simpson's rule — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di simpson's rule, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simpson's rule bertumpu pada pakem cabang ini: syarat CFL membatasi langkah waktu skema eksplisit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simpson's rule dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi simpson's rule diambil kasus yang memuat simpson's rule, lalu simpson's rule dikerjakan mengikuti pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simpson's rule dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simpson's rule harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini simpson's rule dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait simpson's rule") dan subbab berikutnya ("Sintesis sementara mengenai simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan simpson's rule dengan pakem velocity-Verlet menjaga energi dinamika molekular; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian simpson's rule. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok simpson's rule tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai simpson's rule dalam simpson's rule</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; kerangka kerja terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simpson's rule dipahami mengikuti pakem cabang Landasan dan Metode Fisika — galat Monte Carlo menyusut sebanding 1/akar N. Unsur istilah yang menyusunnya (simpson's rule) diurai lebih dulu, sebab kekeliruan pada simpson's rule umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simpson's rule bertumpu pada pakem cabang ini: simetri kontinu berpasangan besaran kekal (Noether). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simpson's rule dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi simpson's rule diambil kasus yang memuat simpson's rule, lalu simpson's rule dikerjakan mengikuti pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simpson's rule dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simpson's rule harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini simpson's rule dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal simpson's rule untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada simpson's rule". Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan simpson's rule dengan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Parameter penentu dan sensitivitasnya pada simpson's rule</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui mekanisme simpson's rule langkah demi langkah; Bukti, data, dan contoh pendukung simpson's rule; Penerapan simpson's rule pada kasus nyata; Batas keabsahan dan kegagalan model simpson's rule. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada simpson's rule sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme simpson's rule langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada simpson's rule. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok simpson's rule tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme simpson's rule langkah demi langkah dalam parameter penentu dan sensitivitasnya pada simpson's rule</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; kerangka kerja terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpson's rule, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Pembaca dikenalkan pada kosakata pokoknya — simpson's rule — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada simpson's rule, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpson's rule.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpson's rule, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada simpson's rule yang memuat simpson's rule: diketahui dan ditanyakan ditulis lebih dulu, pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) diterapkan pada simpson's rule baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpson's rule diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpson's rule, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada simpson's rule. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, simpson's rule meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada simpson's rule. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada simpson's rule ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Popper falsifikasi berhadapan paradigma Kuhn); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada simpson's rule. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simpson's rule dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada simpson's rule</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung simpson's rule pada subbab ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simpson's rule sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada simpson's rule. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simpson's rule diringkas oleh pakem cabang berikut: simetri kontinu berpasangan besaran kekal (Noether). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simpson's rule pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simpson's rule dari awal sampai akhir: rumusan soal, penerapan pakem Popper falsifikasi berhadapan paradigma Kuhn pada simpson's rule, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simpson's rule yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simpson's rule dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada simpson's rule dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme simpson's rule langkah demi langkah") dan subbab berikutnya ("Penerapan simpson's rule pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme simpson's rule langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan simpson's rule pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem velocity-Verlet menjaga energi dinamika molekular; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simpson's rule sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan simpson's rule pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada simpson's rule. Pada akhir subbab, pembaca sanggup membedakan simpson's rule dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada simpson's rule.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan simpson's rule pada kasus nyata dalam parameter penentu dan sensitivitasnya pada simpson's rule</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; kerangka kerja terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simpson's rule dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Popper falsifikasi berhadapan paradigma Kuhn. Unsur istilah yang menyusunnya (simpson's rule) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada simpson's rule umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simpson's rule bertumpu pada pakem cabang ini: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simpson's rule dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada simpson's rule diambil kasus yang memuat simpson's rule, lalu simpson's rule dikerjakan mengikuti pakem sistematik menggeser akurasi; acak menyebar presisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simpson's rule dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simpson's rule harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada simpson's rule. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung simpson's rule") dan subbab berikutnya ("Batas keabsahan dan kegagalan model simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada simpson's rule dengan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada simpson's rule, kekeliruan khas pembaca adalah tertukar antara simpson's rule dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada simpson's rule. Pada akhir subbab, pembaca sanggup membedakan simpson's rule dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada simpson's rule.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada simpson's rule</li>
    <li>Pokok kegagalan model simpson's rule pada subbab ini</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; dimensi hitung terkait: Bayes: posterior sebanding likelihood kali prior</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simpson's rule sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: galat Monte Carlo menyusut sebanding 1/akar N. Pembaca dikenalkan pada kosakata pokoknya — simpson's rule — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada simpson's rule, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simpson's rule diringkas oleh pakem cabang berikut: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simpson's rule pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simpson's rule dari awal sampai akhir: rumusan soal, penerapan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) pada simpson's rule, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simpson's rule yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simpson's rule dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada simpson's rule dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan simpson's rule pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan simpson's rule pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Bayes: posterior sebanding likelihood kali prior; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simpson's rule sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada simpson's rule. Pada akhir subbab, pembaca sanggup membedakan simpson's rule dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada simpson's rule.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang simpson's rule dalam parameter penentu dan sensitivitasnya pada simpson's rule</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; dimensi hitung terkait: Bayes: posterior sebanding likelihood kali prior</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simpson's rule dipahami mengikuti pakem cabang Landasan dan Metode Fisika — galat Monte Carlo menyusut sebanding 1/akar N. Unsur istilah yang menyusunnya (simpson's rule) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada simpson's rule umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simpson's rule bertumpu pada pakem cabang ini: syarat CFL membatasi langkah waktu skema eksplisit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simpson's rule dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada simpson's rule diambil kasus yang memuat simpson's rule, lalu simpson's rule dikerjakan mengikuti pakem Bayes: posterior sebanding likelihood kali prior sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simpson's rule dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simpson's rule harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada simpson's rule. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada simpson's rule untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar simpson's rule". Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada simpson's rule dengan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pertanyaan terbuka seputar simpson's rule</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui besaran penentu dan hubungan dasar simpson's rule; Mekanisme simpson's rule langkah demi langkah; Penerapan simpson's rule pada kasus nyata; Salah tafsir yang lazim mengenai simpson's rule. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar simpson's rule sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian pertanyaan terbuka seputar simpson's rule. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simpson's rule dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar simpson's rule</li>
    <li>Pokok hubungan dasar simpson's rule pada subbab ini</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpson's rule, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: integral kontur = 2 pi i kali jumlah residu (Cauchy). Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar simpson's rule. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpson's rule.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpson's rule, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar simpson's rule yang memuat simpson's rule: diketahui dan ditanyakan ditulis lebih dulu, pakem Popper falsifikasi berhadapan paradigma Kuhn diterapkan pada simpson's rule baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpson's rule diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpson's rule, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar simpson's rule dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme simpson's rule langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, simpson's rule meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar simpson's rule. Ke depan, hasilnya diteruskan ke "Mekanisme simpson's rule langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada simpson's rule ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat Monte Carlo menyusut sebanding 1/akar N); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme simpson's rule langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian pertanyaan terbuka seputar simpson's rule. Pada akhir subbab, pembaca sanggup membedakan simpson's rule dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar simpson's rule.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme simpson's rule langkah demi langkah dalam pertanyaan terbuka seputar simpson's rule</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); kerangka kerja terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simpson's rule dipahami mengikuti pakem cabang Landasan dan Metode Fisika — atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Pembaca dikenalkan pada kosakata pokoknya — simpson's rule — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar simpson's rule, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simpson's rule bertumpu pada pakem cabang ini: galat Monte Carlo menyusut sebanding 1/akar N. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simpson's rule dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar simpson's rule diambil kasus yang memuat simpson's rule, lalu simpson's rule dikerjakan mengikuti pakem sistematik menggeser akurasi; acak menyebar presisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simpson's rule dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simpson's rule harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar simpson's rule dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar simpson's rule") dan subbab berikutnya ("Penerapan simpson's rule pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan simpson's rule pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar simpson's rule dengan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada simpson's rule, kekeliruan khas pembaca adalah tertukar antara simpson's rule dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan simpson's rule pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian pertanyaan terbuka seputar simpson's rule. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simpson's rule — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan simpson's rule pada kasus nyata dalam pertanyaan terbuka seputar simpson's rule</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); dimensi hitung terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simpson's rule dipahami mengikuti pakem cabang Landasan dan Metode Fisika — velocity-Verlet menjaga energi dinamika molekular. Unsur istilah yang menyusunnya (simpson's rule) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar simpson's rule umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simpson's rule bertumpu pada pakem cabang ini: integral kontur = 2 pi i kali jumlah residu (Cauchy). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simpson's rule dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar simpson's rule diambil kasus yang memuat simpson's rule, lalu simpson's rule dikerjakan mengikuti pakem simetri kontinu berpasangan besaran kekal (Noether) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simpson's rule dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simpson's rule harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar simpson's rule. Ruang subbab sebelumnya ("Mekanisme simpson's rule langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme simpson's rule langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar simpson's rule dengan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada simpson's rule, kekeliruan khas pembaca adalah tertukar antara simpson's rule dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian pertanyaan terbuka seputar simpson's rule. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simpson's rule dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai simpson's rule dalam pertanyaan terbuka seputar simpson's rule</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; dimensi hitung terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpson's rule, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Unsur istilah yang menyusunnya (simpson's rule) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar simpson's rule umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpson's rule.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpson's rule, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar simpson's rule yang memuat simpson's rule: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 diterapkan pada simpson's rule baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpson's rule diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpson's rule, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar simpson's rule. Ruang subbab sebelumnya ("Penerapan simpson's rule pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan simpson's rule pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem sistematik menggeser akurasi; acak menyebar presisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada simpson's rule ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian pertanyaan terbuka seputar simpson's rule. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok simpson's rule tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait simpson's rule dalam pertanyaan terbuka seputar simpson's rule</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; kerangka kerja terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simpson's rule sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Unsur istilah yang menyusunnya (simpson's rule) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar simpson's rule umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simpson's rule diringkas oleh pakem cabang berikut: velocity-Verlet menjaga energi dinamika molekular. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simpson's rule pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simpson's rule dari awal sampai akhir: rumusan soal, penerapan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) pada simpson's rule, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simpson's rule yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simpson's rule dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar simpson's rule. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai simpson's rule") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem sistematik menggeser akurasi; acak menyebar presisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simpson's rule sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian pertanyaan terbuka seputar simpson's rule. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok simpson's rule tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam simpson's rule dalam pertanyaan terbuka seputar simpson's rule</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); dimensi hitung terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simpson's rule dipahami mengikuti pakem cabang Landasan dan Metode Fisika — galat Monte Carlo menyusut sebanding 1/akar N. Pembaca dikenalkan pada kosakata pokoknya — simpson's rule — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar simpson's rule, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simpson's rule bertumpu pada pakem cabang ini: sistematik menggeser akurasi; acak menyebar presisi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simpson's rule dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar simpson's rule diambil kasus yang memuat simpson's rule, lalu simpson's rule dikerjakan mengikuti pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simpson's rule dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simpson's rule harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar simpson's rule. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar simpson's rule untuk dipakai pada bab berikutnya, "Studi kasus: metode Euler pada sistem nyata". Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar simpson's rule dengan pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi kasus: metode Euler pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui pengertian metode Euler dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar metode Euler; Salah tafsir yang lazim mengenai metode Euler; Sejarah singkat pemahaman tentang metode Euler. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: metode Euler pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian metode Euler dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian studi kasus: metode Euler pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode Euler — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian metode Euler dalam studi kasus: metode Euler pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode Euler sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Pembaca dikenalkan pada kosakata pokoknya — metode Euler — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: metode Euler pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode Euler diringkas oleh pakem cabang berikut: integral kontur = 2 pi i kali jumlah residu (Cauchy). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode Euler pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode Euler dari awal sampai akhir: rumusan soal, penerapan pakem galat Monte Carlo menyusut sebanding 1/akar N pada metode Euler, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode Euler yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode Euler dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: metode Euler pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode Euler meletakkan bekal bagi seluruh rangkaian studi kasus: metode Euler pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem simetri kontinu berpasangan besaran kekal (Noether); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode Euler sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian studi kasus: metode Euler pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode Euler dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: metode Euler pada sistem nyata</li>
    <li>Pokok hubungan dasar metode Euler pada subbab ini</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode Euler sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Istilah penyusunnya — metode Euler — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: metode Euler pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode Euler diringkas oleh pakem cabang berikut: integral kontur = 2 pi i kali jumlah residu (Cauchy). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode Euler pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode Euler dari awal sampai akhir: rumusan soal, penerapan pakem Popper falsifikasi berhadapan paradigma Kuhn pada metode Euler, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode Euler yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode Euler dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: metode Euler pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian metode Euler dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian metode Euler dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Bayes: posterior sebanding likelihood kali prior; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode Euler sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metode Euler rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: metode Euler pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian studi kasus: metode Euler pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode Euler dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai metode Euler dalam studi kasus: metode Euler pada sistem nyata</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode Euler, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Istilah penyusunnya — metode Euler — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: metode Euler pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode Euler.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode Euler, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: metode Euler pada sistem nyata yang memuat metode Euler: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat CFL membatasi langkah waktu skema eksplisit diterapkan pada metode Euler baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode Euler diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode Euler, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: metode Euler pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metode Euler") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metode Euler" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem galat Monte Carlo menyusut sebanding 1/akar N dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metode Euler ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Popper falsifikasi berhadapan paradigma Kuhn); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian studi kasus: metode Euler pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode Euler — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metode Euler dalam studi kasus: metode Euler pada sistem nyata</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode Euler dipahami mengikuti pakem cabang Landasan dan Metode Fisika — sistematik menggeser akurasi; acak menyebar presisi. Pembaca dikenalkan pada kosakata pokoknya — metode Euler — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: metode Euler pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode Euler bertumpu pada pakem cabang ini: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode Euler dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: metode Euler pada sistem nyata diambil kasus yang memuat metode Euler, lalu metode Euler dikerjakan mengikuti pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode Euler dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode Euler harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: metode Euler pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai metode Euler") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai metode Euler" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan studi kasus: metode Euler pada sistem nyata dengan pakem Popper falsifikasi berhadapan paradigma Kuhn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian studi kasus: metode Euler pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode Euler dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metode Euler dalam studi kasus: metode Euler pada sistem nyata</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; kerangka kerja terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode Euler, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: integral kontur = 2 pi i kali jumlah residu (Cauchy). Istilah penyusunnya — metode Euler — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: metode Euler pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: simetri kontinu berpasangan besaran kekal (Noether). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode Euler.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode Euler, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: metode Euler pada sistem nyata yang memuat metode Euler: diketahui dan ditanyakan ditulis lebih dulu, pakem galat Monte Carlo menyusut sebanding 1/akar N diterapkan pada metode Euler baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode Euler diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode Euler, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: metode Euler pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang metode Euler" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: metode Euler pada sistem nyata untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada simpson's rule". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Bayes: posterior sebanding likelihood kali prior dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Besaran dan hubungan kunci pada simpson's rule</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui besaran penentu dan hubungan dasar simpson's rule; Mekanisme simpson's rule langkah demi langkah; Penerapan simpson's rule pada kasus nyata; Batas keabsahan dan kegagalan model simpson's rule. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada simpson's rule sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian besaran dan hubungan kunci pada simpson's rule. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simpson's rule — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada simpson's rule</li>
    <li>Pokok hubungan dasar simpson's rule pada subbab ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; kerangka kerja terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simpson's rule dipahami mengikuti pakem cabang Landasan dan Metode Fisika — simetri kontinu berpasangan besaran kekal (Noether). Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada simpson's rule. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simpson's rule bertumpu pada pakem cabang ini: Popper falsifikasi berhadapan paradigma Kuhn. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simpson's rule dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada simpson's rule diambil kasus yang memuat simpson's rule, lalu simpson's rule dikerjakan mengikuti pakem syarat CFL membatasi langkah waktu skema eksplisit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simpson's rule dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simpson's rule harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada simpson's rule. Ruang subbab berikutnya ("Mekanisme simpson's rule langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, simpson's rule meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada simpson's rule. Ke depan, hasilnya diteruskan ke "Mekanisme simpson's rule langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada simpson's rule dengan pakem galat Monte Carlo menyusut sebanding 1/akar N; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada simpson's rule, kekeliruan khas pembaca adalah tertukar antara simpson's rule dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme simpson's rule langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian besaran dan hubungan kunci pada simpson's rule. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simpson's rule — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme simpson's rule langkah demi langkah dalam besaran dan hubungan kunci pada simpson's rule</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simpson's rule dipahami mengikuti pakem cabang Landasan dan Metode Fisika — simetri kontinu berpasangan besaran kekal (Noether). Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada simpson's rule. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simpson's rule bertumpu pada pakem cabang ini: integral kontur = 2 pi i kali jumlah residu (Cauchy). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simpson's rule dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada simpson's rule diambil kasus yang memuat simpson's rule, lalu simpson's rule dikerjakan mengikuti pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simpson's rule dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simpson's rule harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada simpson's rule. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar simpson's rule") dan subbab berikutnya ("Penerapan simpson's rule pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan simpson's rule pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada simpson's rule dengan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada simpson's rule, kekeliruan khas pembaca adalah tertukar antara simpson's rule dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan simpson's rule pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian besaran dan hubungan kunci pada simpson's rule. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simpson's rule dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan simpson's rule pada kasus nyata dalam besaran dan hubungan kunci pada simpson's rule</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dimensi hitung terkait: Bayes: posterior sebanding likelihood kali prior</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simpson's rule dipahami mengikuti pakem cabang Landasan dan Metode Fisika — simetri kontinu berpasangan besaran kekal (Noether). Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada simpson's rule. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simpson's rule bertumpu pada pakem cabang ini: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simpson's rule dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada simpson's rule diambil kasus yang memuat simpson's rule, lalu simpson's rule dikerjakan mengikuti pakem sistematik menggeser akurasi; acak menyebar presisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simpson's rule dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simpson's rule harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada simpson's rule dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme simpson's rule langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme simpson's rule langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada simpson's rule dengan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada simpson's rule, kekeliruan khas pembaca adalah tertukar antara simpson's rule dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian besaran dan hubungan kunci pada simpson's rule. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok simpson's rule tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada simpson's rule</li>
    <li>Pokok kegagalan model simpson's rule pada subbab ini</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); kerangka kerja terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simpson's rule sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada simpson's rule. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simpson's rule diringkas oleh pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simpson's rule pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simpson's rule dari awal sampai akhir: rumusan soal, penerapan pakem sistematik menggeser akurasi; acak menyebar presisi pada simpson's rule, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simpson's rule yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simpson's rule dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada simpson's rule. Ruang subbab sebelumnya ("Penerapan simpson's rule pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan simpson's rule pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simpson's rule sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian besaran dan hubungan kunci pada simpson's rule. Pada akhir subbab, pembaca sanggup membedakan simpson's rule dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada simpson's rule.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait simpson's rule dalam besaran dan hubungan kunci pada simpson's rule</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpson's rule, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Unsur istilah yang menyusunnya (simpson's rule) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada simpson's rule umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpson's rule.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpson's rule, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada simpson's rule yang memuat simpson's rule: diketahui dan ditanyakan ditulis lebih dulu, pakem sistematik menggeser akurasi; acak menyebar presisi diterapkan pada simpson's rule baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpson's rule diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpson's rule, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada simpson's rule dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model simpson's rule") dan subbab berikutnya ("Sejarah singkat pemahaman tentang simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Bayes: posterior sebanding likelihood kali prior dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian besaran dan hubungan kunci pada simpson's rule. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simpson's rule dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang simpson's rule dalam besaran dan hubungan kunci pada simpson's rule</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); kerangka kerja terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simpson's rule sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada simpson's rule. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simpson's rule diringkas oleh pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simpson's rule pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simpson's rule dari awal sampai akhir: rumusan soal, penerapan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) pada simpson's rule, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simpson's rule yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simpson's rule dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada simpson's rule. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait simpson's rule") dan subbab berikutnya ("Sintesis sementara mengenai simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem sistematik menggeser akurasi; acak menyebar presisi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simpson's rule sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian besaran dan hubungan kunci pada simpson's rule. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simpson's rule dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai simpson's rule dalam besaran dan hubungan kunci pada simpson's rule</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpson's rule, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada simpson's rule. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: velocity-Verlet menjaga energi dinamika molekular. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpson's rule.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpson's rule, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada simpson's rule yang memuat simpson's rule: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat CFL membatasi langkah waktu skema eksplisit diterapkan pada simpson's rule baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpson's rule diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpson's rule, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada simpson's rule dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada simpson's rule untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang runge-Kutta 4th order". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Salah tafsir yang lazim tentang runge-Kutta 4th order</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui pengertian runge-Kutta 4th order dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung runge-Kutta 4th order; Batas keabsahan dan kegagalan model runge-Kutta 4th order; Salah tafsir yang lazim mengenai runge-Kutta 4th order. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang runge-Kutta 4th order sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian runge-Kutta 4th order dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian salah tafsir yang lazim tentang runge-Kutta 4th order. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil runge-Kutta 4th order dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian runge-Kutta 4th order dalam salah tafsir yang lazim tentang runge-Kutta 4th order</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; kerangka kerja terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: runge-Kutta 4th order dipahami mengikuti pakem cabang Landasan dan Metode Fisika — simetri kontinu berpasangan besaran kekal (Noether). Unsur istilah yang menyusunnya (runge-Kutta 4th order) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang runge-Kutta 4th order umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada runge-Kutta 4th order bertumpu pada pakem cabang ini: velocity-Verlet menjaga energi dinamika molekular. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal runge-Kutta 4th order dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang runge-Kutta 4th order diambil kasus yang memuat runge-Kutta 4th order, lalu runge-Kutta 4th order dikerjakan mengikuti pakem sistematik menggeser akurasi; acak menyebar presisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data runge-Kutta 4th order dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga runge-Kutta 4th order harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang runge-Kutta 4th order. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, runge-Kutta 4th order meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang runge-Kutta 4th order. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang runge-Kutta 4th order dengan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian salah tafsir yang lazim tentang runge-Kutta 4th order. Pada akhir subbab, pembaca sanggup membedakan runge-Kutta 4th order dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang runge-Kutta 4th order.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang runge-Kutta 4th order</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung runge-Kutta 4th order pada subbab ini</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); kerangka kerja terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: runge-Kutta 4th order dipahami mengikuti pakem cabang Landasan dan Metode Fisika — galat Monte Carlo menyusut sebanding 1/akar N. Pembaca dikenalkan pada kosakata pokoknya — runge-Kutta 4th order — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang runge-Kutta 4th order, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada runge-Kutta 4th order bertumpu pada pakem cabang ini: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal runge-Kutta 4th order dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang runge-Kutta 4th order diambil kasus yang memuat runge-Kutta 4th order, lalu runge-Kutta 4th order dikerjakan mengikuti pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data runge-Kutta 4th order dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga runge-Kutta 4th order harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang runge-Kutta 4th order. Ruang subbab sebelumnya ("Pengertian runge-Kutta 4th order dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian runge-Kutta 4th order dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang runge-Kutta 4th order dengan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian salah tafsir yang lazim tentang runge-Kutta 4th order. Pada akhir subbab, pembaca sanggup membedakan runge-Kutta 4th order dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang runge-Kutta 4th order.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang runge-Kutta 4th order</li>
    <li>Pokok kegagalan model runge-Kutta 4th order pada subbab ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; kerangka kerja terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti runge-Kutta 4th order sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Pembaca dikenalkan pada kosakata pokoknya — runge-Kutta 4th order — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang runge-Kutta 4th order, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur runge-Kutta 4th order diringkas oleh pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi runge-Kutta 4th order pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus runge-Kutta 4th order dari awal sampai akhir: rumusan soal, penerapan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) pada runge-Kutta 4th order, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data runge-Kutta 4th order yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang runge-Kutta 4th order dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang runge-Kutta 4th order dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung runge-Kutta 4th order") dan subbab berikutnya ("Salah tafsir yang lazim mengenai runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung runge-Kutta 4th order" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil runge-Kutta 4th order sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian salah tafsir yang lazim tentang runge-Kutta 4th order. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai runge-Kutta 4th order — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai runge-Kutta 4th order dalam salah tafsir yang lazim tentang runge-Kutta 4th order</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; dimensi hitung terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah runge-Kutta 4th order, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Istilah penyusunnya — runge-Kutta 4th order — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang runge-Kutta 4th order. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks runge-Kutta 4th order.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada runge-Kutta 4th order, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang runge-Kutta 4th order yang memuat runge-Kutta 4th order: diketahui dan ditanyakan ditulis lebih dulu, pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 diterapkan pada runge-Kutta 4th order baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada runge-Kutta 4th order diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada runge-Kutta 4th order, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang runge-Kutta 4th order dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model runge-Kutta 4th order") dan subbab berikutnya ("Sejarah singkat pemahaman tentang runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model runge-Kutta 4th order" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem simetri kontinu berpasangan besaran kekal (Noether) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada runge-Kutta 4th order ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian salah tafsir yang lazim tentang runge-Kutta 4th order. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil runge-Kutta 4th order dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang runge-Kutta 4th order dalam salah tafsir yang lazim tentang runge-Kutta 4th order</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti runge-Kutta 4th order sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Istilah penyusunnya — runge-Kutta 4th order — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang runge-Kutta 4th order. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur runge-Kutta 4th order diringkas oleh pakem cabang berikut: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi runge-Kutta 4th order pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus runge-Kutta 4th order dari awal sampai akhir: rumusan soal, penerapan pakem Bayes: posterior sebanding likelihood kali prior pada runge-Kutta 4th order, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data runge-Kutta 4th order yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang runge-Kutta 4th order dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang runge-Kutta 4th order. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai runge-Kutta 4th order") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai runge-Kutta 4th order" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem galat Monte Carlo menyusut sebanding 1/akar N; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil runge-Kutta 4th order sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian salah tafsir yang lazim tentang runge-Kutta 4th order. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil runge-Kutta 4th order dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan runge-Kutta 4th order dalam salah tafsir yang lazim tentang runge-Kutta 4th order</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; kerangka kerja terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: runge-Kutta 4th order dipahami mengikuti pakem cabang Landasan dan Metode Fisika — syarat CFL membatasi langkah waktu skema eksplisit. Istilah penyusunnya — runge-Kutta 4th order — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang runge-Kutta 4th order. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada runge-Kutta 4th order bertumpu pada pakem cabang ini: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal runge-Kutta 4th order dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang runge-Kutta 4th order diambil kasus yang memuat runge-Kutta 4th order, lalu runge-Kutta 4th order dikerjakan mengikuti pakem sistematik menggeser akurasi; acak menyebar presisi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data runge-Kutta 4th order dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga runge-Kutta 4th order harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang runge-Kutta 4th order. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang runge-Kutta 4th order") dan subbab berikutnya ("Sintesis sementara mengenai runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang runge-Kutta 4th order" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai runge-Kutta 4th order", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang runge-Kutta 4th order dengan pakem velocity-Verlet menjaga energi dinamika molekular; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada runge-Kutta 4th order, kekeliruan khas pembaca adalah tertukar antara runge-Kutta 4th order dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai runge-Kutta 4th order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan runge-Kutta 4th order secara tepat dalam rangkaian salah tafsir yang lazim tentang runge-Kutta 4th order. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai runge-Kutta 4th order — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai runge-Kutta 4th order dalam salah tafsir yang lazim tentang runge-Kutta 4th order</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); dimensi hitung terkait: integral kontur = 2 pi i kali jumlah residu (Cauchy)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: runge-Kutta 4th order dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Istilah penyusunnya — runge-Kutta 4th order — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang runge-Kutta 4th order. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada runge-Kutta 4th order bertumpu pada pakem cabang ini: Bayes: posterior sebanding likelihood kali prior. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal runge-Kutta 4th order dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang runge-Kutta 4th order diambil kasus yang memuat runge-Kutta 4th order, lalu runge-Kutta 4th order dikerjakan mengikuti pakem syarat CFL membatasi langkah waktu skema eksplisit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data runge-Kutta 4th order dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga runge-Kutta 4th order harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang runge-Kutta 4th order. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan runge-Kutta 4th order") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan runge-Kutta 4th order" sebagai bekal masuk; tanpa bekal itu, runge-Kutta 4th order kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang runge-Kutta 4th order untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami simpson's rule". Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang runge-Kutta 4th order dengan pakem velocity-Verlet menjaga energi dinamika molekular; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Perbandingan pendekatan dalam memahami simpson's rule</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui besaran penentu dan hubungan dasar simpson's rule; Mekanisme simpson's rule langkah demi langkah; Bukti, data, dan contoh pendukung simpson's rule; Salah tafsir yang lazim mengenai simpson's rule. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami simpson's rule sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian perbandingan pendekatan dalam memahami simpson's rule. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simpson's rule — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami simpson's rule</li>
    <li>Pokok hubungan dasar simpson's rule pada subbab ini</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simpson's rule sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: galat Monte Carlo menyusut sebanding 1/akar N. Pembaca dikenalkan pada kosakata pokoknya — simpson's rule — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami simpson's rule, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simpson's rule diringkas oleh pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simpson's rule pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simpson's rule dari awal sampai akhir: rumusan soal, penerapan pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) pada simpson's rule, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simpson's rule yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simpson's rule dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami simpson's rule dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme simpson's rule langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, simpson's rule meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami simpson's rule. Ke depan, hasilnya diteruskan ke "Mekanisme simpson's rule langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simpson's rule sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada simpson's rule rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami simpson's rule. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme simpson's rule langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian perbandingan pendekatan dalam memahami simpson's rule. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simpson's rule — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme simpson's rule langkah demi langkah dalam perbandingan pendekatan dalam memahami simpson's rule</li>
    <li>Kerangka: velocity-Verlet menjaga energi dinamika molekular; dimensi hitung terkait: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simpson's rule sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: velocity-Verlet menjaga energi dinamika molekular. Pembaca dikenalkan pada kosakata pokoknya — simpson's rule — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami simpson's rule, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simpson's rule diringkas oleh pakem cabang berikut: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simpson's rule pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simpson's rule dari awal sampai akhir: rumusan soal, penerapan pakem Popper falsifikasi berhadapan paradigma Kuhn pada simpson's rule, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simpson's rule yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simpson's rule dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami simpson's rule. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar simpson's rule") dan subbab berikutnya ("Bukti, data, dan contoh pendukung simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simpson's rule sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada simpson's rule rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami simpson's rule. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian perbandingan pendekatan dalam memahami simpson's rule. Pada akhir subbab, pembaca sanggup membedakan simpson's rule dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami simpson's rule.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami simpson's rule</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung simpson's rule pada subbab ini</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpson's rule, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: velocity-Verlet menjaga energi dinamika molekular. Pembaca dikenalkan pada kosakata pokoknya — simpson's rule — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami simpson's rule, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpson's rule.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpson's rule, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami simpson's rule yang memuat simpson's rule: diketahui dan ditanyakan ditulis lebih dulu, pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 diterapkan pada simpson's rule baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpson's rule diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpson's rule, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami simpson's rule. Ruang subbab sebelumnya ("Mekanisme simpson's rule langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme simpson's rule langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian perbandingan pendekatan dalam memahami simpson's rule. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simpson's rule dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai simpson's rule dalam perbandingan pendekatan dalam memahami simpson's rule</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpson's rule, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Popper falsifikasi berhadapan paradigma Kuhn. Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami simpson's rule. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpson's rule.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpson's rule, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami simpson's rule yang memuat simpson's rule: diketahui dan ditanyakan ditulis lebih dulu, pakem simetri kontinu berpasangan besaran kekal (Noether) diterapkan pada simpson's rule baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpson's rule diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpson's rule, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami simpson's rule. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung simpson's rule") dan subbab berikutnya ("Sejarah singkat pemahaman tentang simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada simpson's rule ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat Monte Carlo menyusut sebanding 1/akar N); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian perbandingan pendekatan dalam memahami simpson's rule. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok simpson's rule tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang simpson's rule dalam perbandingan pendekatan dalam memahami simpson's rule</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpson's rule, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Bayes: posterior sebanding likelihood kali prior. Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami simpson's rule. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpson's rule.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpson's rule, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami simpson's rule yang memuat simpson's rule: diketahui dan ditanyakan ditulis lebih dulu, pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) diterapkan pada simpson's rule baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpson's rule diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpson's rule, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami simpson's rule. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai simpson's rule") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian perbandingan pendekatan dalam memahami simpson's rule. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simpson's rule dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan simpson's rule dalam perbandingan pendekatan dalam memahami simpson's rule</li>
    <li>Kerangka: Bayes: posterior sebanding likelihood kali prior; dimensi hitung terkait: simetri kontinu berpasangan besaran kekal (Noether)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simpson's rule sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: simetri kontinu berpasangan besaran kekal (Noether). Istilah penyusunnya — simpson's rule — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami simpson's rule. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simpson's rule diringkas oleh pakem cabang berikut: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simpson's rule pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simpson's rule dari awal sampai akhir: rumusan soal, penerapan pakem galat Monte Carlo menyusut sebanding 1/akar N pada simpson's rule, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simpson's rule yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simpson's rule dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami simpson's rule. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang simpson's rule") dan subbab berikutnya ("Sintesis sementara mengenai simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai simpson's rule", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simpson's rule sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada simpson's rule rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami simpson's rule. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai simpson's rule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simpson's rule secara tepat dalam rangkaian perbandingan pendekatan dalam memahami simpson's rule. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok simpson's rule tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai simpson's rule dalam perbandingan pendekatan dalam memahami simpson's rule</li>
    <li>Kerangka: syarat CFL membatasi langkah waktu skema eksplisit; dimensi hitung terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simpson's rule, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: sistematik menggeser akurasi; acak menyebar presisi. Pembaca dikenalkan pada kosakata pokoknya — simpson's rule — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami simpson's rule, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simpson's rule.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simpson's rule, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami simpson's rule yang memuat simpson's rule: diketahui dan ditanyakan ditulis lebih dulu, pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 diterapkan pada simpson's rule baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simpson's rule diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simpson's rule, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami simpson's rule. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan simpson's rule") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan simpson's rule" sebagai bekal masuk; tanpa bekal itu, simpson's rule kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami simpson's rule untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang metode Euler". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Popper falsifikasi berhadapan paradigma Kuhn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Sejarah perkembangan pemahaman tentang metode Euler</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui besaran penentu dan hubungan dasar metode Euler; Mekanisme metode Euler langkah demi langkah; Bukti, data, dan contoh pendukung metode Euler; Batas keabsahan dan kegagalan model metode Euler. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang metode Euler sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang metode Euler. Pada akhir subbab, pembaca sanggup membedakan metode Euler dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang metode Euler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang metode Euler</li>
    <li>Pokok hubungan dasar metode Euler pada subbab ini</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; kerangka kerja terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode Euler dipahami mengikuti pakem cabang Landasan dan Metode Fisika — Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Unsur istilah yang menyusunnya (metode Euler) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang metode Euler umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode Euler bertumpu pada pakem cabang ini: Popper falsifikasi berhadapan paradigma Kuhn. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode Euler dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang metode Euler diambil kasus yang memuat metode Euler, lalu metode Euler dikerjakan mengikuti pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode Euler dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode Euler harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang metode Euler. Ruang subbab berikutnya ("Mekanisme metode Euler langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode Euler meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang metode Euler. Ke depan, hasilnya diteruskan ke "Mekanisme metode Euler langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang metode Euler dengan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metode Euler, kekeliruan khas pembaca adalah tertukar antara metode Euler dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme metode Euler langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang metode Euler. Pada akhir subbab, pembaca sanggup membedakan metode Euler dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang metode Euler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metode Euler langkah demi langkah dalam sejarah perkembangan pemahaman tentang metode Euler</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); kerangka kerja terkait: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode Euler, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: syarat CFL membatasi langkah waktu skema eksplisit. Istilah penyusunnya — metode Euler — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang metode Euler. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: integral kontur = 2 pi i kali jumlah residu (Cauchy). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode Euler.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode Euler, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang metode Euler yang memuat metode Euler: diketahui dan ditanyakan ditulis lebih dulu, pakem simetri kontinu berpasangan besaran kekal (Noether) diterapkan pada metode Euler baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode Euler diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode Euler, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang metode Euler. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metode Euler") dan subbab berikutnya ("Bukti, data, dan contoh pendukung metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metode Euler" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Popper falsifikasi berhadapan paradigma Kuhn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metode Euler ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (integral kontur = 2 pi i kali jumlah residu (Cauchy)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang metode Euler. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode Euler tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang metode Euler</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metode Euler pada subbab ini</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); dimensi hitung terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode Euler sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: velocity-Verlet menjaga energi dinamika molekular. Pembaca dikenalkan pada kosakata pokoknya — metode Euler — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang metode Euler, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode Euler diringkas oleh pakem cabang berikut: integral kontur = 2 pi i kali jumlah residu (Cauchy). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode Euler pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode Euler dari awal sampai akhir: rumusan soal, penerapan pakem simetri kontinu berpasangan besaran kekal (Noether) pada metode Euler, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode Euler yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode Euler dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang metode Euler. Ruang subbab sebelumnya ("Mekanisme metode Euler langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme metode Euler langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem syarat CFL membatasi langkah waktu skema eksplisit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode Euler sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang metode Euler. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode Euler tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang metode Euler</li>
    <li>Pokok kegagalan model metode Euler pada subbab ini</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); kerangka kerja terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode Euler dipahami mengikuti pakem cabang Landasan dan Metode Fisika — simetri kontinu berpasangan besaran kekal (Noether). Pembaca dikenalkan pada kosakata pokoknya — metode Euler — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang metode Euler, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode Euler bertumpu pada pakem cabang ini: galat Monte Carlo menyusut sebanding 1/akar N. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode Euler dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang metode Euler diambil kasus yang memuat metode Euler, lalu metode Euler dikerjakan mengikuti pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode Euler dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode Euler harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang metode Euler dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metode Euler") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metode Euler" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang metode Euler dengan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang metode Euler. Pada akhir subbab, pembaca sanggup membedakan metode Euler dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang metode Euler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metode Euler dalam sejarah perkembangan pemahaman tentang metode Euler</li>
    <li>Kerangka: atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06; kerangka kerja terkait: Bayes: posterior sebanding likelihood kali prior</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode Euler, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: velocity-Verlet menjaga energi dinamika molekular. Pembaca dikenalkan pada kosakata pokoknya — metode Euler — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang metode Euler, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode Euler.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode Euler, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang metode Euler yang memuat metode Euler: diketahui dan ditanyakan ditulis lebih dulu, pakem syarat CFL membatasi langkah waktu skema eksplisit diterapkan pada metode Euler baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode Euler diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode Euler, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang metode Euler. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metode Euler") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model metode Euler" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem sistematik menggeser akurasi; acak menyebar presisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metode Euler ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Popper falsifikasi berhadapan paradigma Kuhn); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang metode Euler. Pada akhir subbab, pembaca sanggup membedakan metode Euler dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang metode Euler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metode Euler dalam sejarah perkembangan pemahaman tentang metode Euler</li>
    <li>Kerangka: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N); kerangka kerja terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode Euler sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: integral kontur = 2 pi i kali jumlah residu (Cauchy). Istilah penyusunnya — metode Euler — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang metode Euler. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode Euler diringkas oleh pakem cabang berikut: galat Monte Carlo menyusut sebanding 1/akar N. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode Euler pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode Euler dari awal sampai akhir: rumusan soal, penerapan pakem atraktor Lorenz sigma=10, rho=28, beta=8/3 berdimensi ±2,06 pada metode Euler, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode Euler yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode Euler dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang metode Euler dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan metode Euler") dan subbab berikutnya ("Sintesis sementara mengenai metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan metode Euler" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metode Euler", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode Euler sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai metode Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Euler secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang metode Euler. Pada akhir subbab, pembaca sanggup membedakan metode Euler dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang metode Euler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metode Euler dalam sejarah perkembangan pemahaman tentang metode Euler</li>
    <li>Kerangka: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692; dimensi hitung terkait: sistematik menggeser akurasi; acak menyebar presisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode Euler, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Istilah penyusunnya — metode Euler — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang metode Euler. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode Euler.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode Euler, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang metode Euler yang memuat metode Euler: diketahui dan ditanyakan ditulis lebih dulu, pakem Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N) diterapkan pada metode Euler baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode Euler diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode Euler, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang metode Euler dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam metode Euler") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam metode Euler" sebagai bekal masuk; tanpa bekal itu, metode Euler kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang metode Euler untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi". Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem Popper falsifikasi berhadapan paradigma Kuhn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Metode Numerik: Integrasi dan Diferensiasi" (Bidang Fisika, cabang Landasan dan Metode Fisika, kelompok Fisika Komputasi dan Simulasi). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; kerangka kerja terkait: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Popper falsifikasi berhadapan paradigma Kuhn. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem cabang berikut: simetri kontinu berpasangan besaran kekal (Noether). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy) pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi. Ruang subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem velocity-Verlet menjaga energi dinamika molekular; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem simetri kontinu berpasangan besaran kekal (Noether), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Popper falsifikasi berhadapan paradigma Kuhn; dimensi hitung terkait: galat Monte Carlo menyusut sebanding 1/akar N</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem cabang Landasan dan Metode Fisika — syarat CFL membatasi langkah waktu skema eksplisit. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem cabang ini: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem velocity-Verlet menjaga energi dinamika molekular sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Landasan dan Metode Fisika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi dengan pakem sistematik menggeser akurasi; acak menyebar presisi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: integral kontur = 2 pi i kali jumlah residu (Cauchy); kerangka kerja terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: Chauvenet menolak titik berpelaung deviasi &lt; 1/(2N). Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem cabang berikut: velocity-Verlet menjaga energi dinamika molekular. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem sistematik menggeser akurasi; acak menyebar presisi pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem Bayes: posterior sebanding likelihood kali prior; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: sistematik menggeser akurasi; acak menyebar presisi; dimensi hitung terkait: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: velocity-Verlet menjaga energi dinamika molekular. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: syarat CFL membatasi langkah waktu skema eksplisit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem galat Monte Carlo menyusut sebanding 1/akar N diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (syarat CFL membatasi langkah waktu skema eksplisit); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: galat Monte Carlo menyusut sebanding 1/akar N; dimensi hitung terkait: Popper falsifikasi berhadapan paradigma Kuhn</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Popper falsifikasi berhadapan paradigma Kuhn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem velocity-Verlet menjaga energi dinamika molekular diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem sistematik menggeser akurasi; acak menyebar presisi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; kerangka kerja terkait: velocity-Verlet menjaga energi dinamika molekular</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem cabang Landasan dan Metode Fisika: galat Monte Carlo menyusut sebanding 1/akar N. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem cabang berikut: integral kontur = 2 pi i kali jumlah residu (Cauchy). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem sistematik menggeser akurasi; acak menyebar presisi pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Landasan dan Metode Fisika ditopang oleh pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem integral kontur = 2 pi i kali jumlah residu (Cauchy), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: simetri kontinu berpasangan besaran kekal (Noether); dimensi hitung terkait: syarat CFL membatasi langkah waktu skema eksplisit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem cabang Landasan dan Metode Fisika: Popper falsifikasi berhadapan paradigma Kuhn. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: sistematik menggeser akurasi; acak menyebar presisi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem peta logistik menumpuk chaos di r ±3,56995; delta Feigenbaum 4,6692 diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: metode Numerik: Integrasi dan Diferensiasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Fisika Komputasi dan Simulasi. Pada peta cabang Landasan dan Metode Fisika, pokok ini bertumpu pada pakem atraktor Henon a=1,4 b=0,3 berdimensi fraktal ±1,26 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
